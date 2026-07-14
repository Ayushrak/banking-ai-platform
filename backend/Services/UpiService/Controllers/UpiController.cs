using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using UpiService.Data;
using UpiService.Models;
using Banking.Shared.Models;

namespace UpiService.Controllers;

[ApiController]
[Route("api/v1/upi")]
public class UpiController : ControllerBase
{
    private readonly UpiDbContext _context;
    private readonly ILogger<UpiController> _logger;

    public UpiController(UpiDbContext context, ILogger<UpiController> logger)
    {
        _context = context;
        _logger = logger;
    }

    /// <summary>
    /// Initiate a UPI payment transaction
    /// </summary>
    [HttpPost("initiate")]
    [ProducesResponseType(typeof(ApiResponse<UpiTransactionResponse>), 200)]
    [ProducesResponseType(typeof(ApiResponse<UpiTransactionResponse>), 400)]
    public async Task<ActionResult<ApiResponse<UpiTransactionResponse>>> InitiatePayment([FromBody] InitiateUpiRequest request)
    {
        try
        {
            _logger.LogInformation("Initiating UPI payment from {SenderId} to {RecipientVpa} for ₹{Amount}",
                request.SenderId, request.RecipientVpa, request.Amount);

            // Validate VPA (in production, call actual UPI validation API)
            if (!await ValidateVpa(request.RecipientVpa))
            {
                return BadRequest(ApiResponse<UpiTransactionResponse>.ErrorResponse(
                    "Invalid recipient VPA",
                    new List<string> { "VPA validation failed" }
                ));
            }

            // Create transaction
            var transaction = new UpiTransaction
            {
                SenderId = request.SenderId,
                RecipientVpa = request.RecipientVpa,
                Amount = request.Amount,
                Description = request.Description,
                Status = TransactionStatus.Processing,
                TransactionReference = $"UPI{DateTime.UtcNow:yyyyMMddHHmmss}{Guid.NewGuid().ToString("N")[..8]}"
            };

            _context.UpiTransactions.Add(transaction);
            await _context.SaveChangesAsync();

            // Simulate payment processing (in production, integrate with NPCI/payment gateway)
            var success = await ProcessPayment(transaction);

            transaction.Status = success ? TransactionStatus.Completed : TransactionStatus.Failed;
            transaction.CompletedAt = DateTime.UtcNow;
            
            if (!success)
            {
                transaction.FailureReason = "Insufficient balance or payment gateway error";
            }

            await _context.SaveChangesAsync();

            var response = new UpiTransactionResponse
            {
                TransactionId = transaction.Id,
                Status = transaction.Status,
                Message = success ? "Payment completed successfully" : "Payment failed",
                TransactionReference = transaction.TransactionReference
            };

            _logger.LogInformation("UPI transaction {TransactionId} {Status}",
                transaction.Id, transaction.Status);

            return Ok(ApiResponse<UpiTransactionResponse>.SuccessResponse(response));
        }
        catch (Exception ex)
        {
            _logger.LogError(ex, "Error processing UPI payment");
            return StatusCode(500, ApiResponse<UpiTransactionResponse>.ErrorResponse(
                "Payment processing failed",
                new List<string> { ex.Message }
            ));
        }
    }

    /// <summary>
    /// Get transaction status by ID
    /// </summary>
    [HttpGet("status/{transactionId}")]
    [ProducesResponseType(typeof(ApiResponse<UpiTransactionResponse>), 200)]
    [ProducesResponseType(typeof(ApiResponse<UpiTransactionResponse>), 404)]
    public async Task<ActionResult<ApiResponse<UpiTransactionResponse>>> GetStatus(Guid transactionId)
    {
        var transaction = await _context.UpiTransactions.FindAsync(transactionId);

        if (transaction == null)
        {
            return NotFound(ApiResponse<UpiTransactionResponse>.ErrorResponse("Transaction not found"));
        }

        var response = new UpiTransactionResponse
        {
            TransactionId = transaction.Id,
            Status = transaction.Status,
            Message = GetStatusMessage(transaction.Status),
            TransactionReference = transaction.TransactionReference
        };

        return Ok(ApiResponse<UpiTransactionResponse>.SuccessResponse(response));
    }

    /// <summary>
    /// Validate UPI VPA address
    /// </summary>
    [HttpPost("validate-vpa")]
    [ProducesResponseType(typeof(ApiResponse<bool>), 200)]
    public async Task<ActionResult<ApiResponse<bool>>> ValidateVpaEndpoint([FromBody] string vpa)
    {
        var isValid = await ValidateVpa(vpa);
        return Ok(ApiResponse<bool>.SuccessResponse(isValid, 
            isValid ? "VPA is valid" : "VPA is invalid"));
    }

    /// <summary>
    /// Get transaction history for a user
    /// </summary>
    [HttpGet("history/{userId}")]
    [ProducesResponseType(typeof(ApiResponse<List<UpiTransaction>>), 200)]
    public async Task<ActionResult<ApiResponse<List<UpiTransaction>>>> GetHistory(
        string userId, 
        [FromQuery] int limit = 20,
        [FromQuery] int offset = 0)
    {
        var transactions = await _context.UpiTransactions
            .Where(t => t.SenderId == userId)
            .OrderByDescending(t => t.CreatedAt)
            .Skip(offset)
            .Take(limit)
            .ToListAsync();

        return Ok(ApiResponse<List<UpiTransaction>>.SuccessResponse(transactions));
    }

    // Helper methods
    private async Task<bool> ValidateVpa(string vpa)
    {
        // In production: call NPCI API or payment gateway
        await Task.Delay(100); // Simulate API call
        
        // Simple validation for demo
        return vpa.Contains('@') && vpa.Split('@').Length == 2;
    }

    private async Task<bool> ProcessPayment(UpiTransaction transaction)
    {
        // In production: integrate with NPCI/UPI payment gateway
        await Task.Delay(500); // Simulate processing time
        
        // Simulate 95% success rate for demo
        return new Random().Next(100) < 95;
    }

    private static string GetStatusMessage(TransactionStatus status)
    {
        return status switch
        {
            TransactionStatus.Initiated => "Transaction initiated",
            TransactionStatus.Processing => "Payment is being processed",
            TransactionStatus.Completed => "Payment completed successfully",
            TransactionStatus.Failed => "Payment failed",
            TransactionStatus.Reversed => "Payment reversed",
            _ => "Unknown status"
        };
    }
}
