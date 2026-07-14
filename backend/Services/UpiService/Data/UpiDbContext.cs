using Microsoft.EntityFrameworkCore;
using UpiService.Models;

namespace UpiService.Data;

public class UpiDbContext : DbContext
{
    public UpiDbContext(DbContextOptions<UpiDbContext> options) : base(options)
    {
    }

    public DbSet<UpiTransaction> UpiTransactions { get; set; }

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder);

        modelBuilder.Entity<UpiTransaction>(entity =>
        {
            entity.HasKey(e => e.Id);
            entity.HasIndex(e => e.SenderId);
            entity.HasIndex(e => e.RecipientVpa);
            entity.HasIndex(e => e.CreatedAt);
            entity.HasIndex(e => e.TransactionReference);
            
            entity.Property(e => e.Amount).HasPrecision(18, 2);
        });
    }
}
