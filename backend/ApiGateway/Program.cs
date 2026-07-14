using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.IdentityModel.Tokens;
using System.Text;
using Yarp.ReverseProxy.Transforms;
using Serilog;
using OpenTelemetry.Metrics;
using OpenTelemetry.Trace;
using OpenTelemetry.Resources;

// Configure Serilog
Log.Logger = new LoggerConfiguration()
    .WriteTo.Console()
    .WriteTo.File("logs/gateway-.txt", rollingInterval: RollingInterval.Day)
    .CreateLogger();

var builder = WebApplication.CreateBuilder(args);

// Use Serilog
builder.Host.UseSerilog();

// Add services to the container
builder.Services.AddControllers();
builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen(options =>
{
    options.SwaggerDoc("v1", new()
    {
        Title = "Banking AI Platform - API Gateway",
        Version = "v1",
        Description = "Production-grade banking platform with AI agents"
    });
    
    // Add JWT authentication to Swagger
    options.AddSecurityDefinition("Bearer", new()
    {
        Name = "Authorization",
        Type = Microsoft.OpenApi.Models.SecuritySchemeType.Http,
        Scheme = "Bearer",
        BearerFormat = "JWT",
        Description = "Enter JWT token"
    });
    
    options.AddSecurityRequirement(new()
    {
        {
            new()
            {
                Reference = new()
                {
                    Type = Microsoft.OpenApi.Models.ReferenceType.SecurityScheme,
                    Id = "Bearer"
                }
            },
            Array.Empty<string>()
        }
    });
});

// JWT Authentication
var jwtSecret = builder.Configuration["JWT_SECRET"] ?? "your-super-secret-jwt-key-change-this-in-production-min-32-chars";
var jwtIssuer = builder.Configuration["JWT_ISSUER"] ?? "BankingAIPlatform";
var jwtAudience = builder.Configuration["JWT_AUDIENCE"] ?? "BankingAPIClients";

builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = jwtIssuer,
            ValidAudience = jwtAudience,
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwtSecret))
        };
    });

builder.Services.AddAuthorization();

// CORS
builder.Services.AddCors(options =>
{
    options.AddPolicy("AllowAll", policy =>
    {
        policy.AllowAnyOrigin()
              .AllowAnyMethod()
              .AllowAnyHeader();
    });
});

// Health Checks
builder.Services.AddHealthChecks()
    .AddRedis(builder.Configuration["REDIS_URL"] ?? "localhost:6379", name: "redis")
    .AddNpgSql(builder.Configuration["POSTGRES_URL"] ?? "Host=localhost;Database=banking_db;Username=banking;Password=banking123", name: "postgres");

// OpenTelemetry (FREE Observability)
builder.Services.AddOpenTelemetry()
    .ConfigureResource(resource => resource.AddService("ApiGateway"))
    .WithMetrics(metrics =>
    {
        metrics
            .AddAspNetCoreInstrumentation()
            .AddHttpClientInstrumentation()
            .AddRuntimeInstrumentation()
            .AddPrometheusExporter();
    })
    .WithTracing(tracing =>
    {
        tracing
            .AddAspNetCoreInstrumentation()
            .AddHttpClientInstrumentation()
            .AddSource("Yarp.ReverseProxy")
            .AddJaegerExporter(options =>
            {
                options.AgentHost = builder.Configuration["JAEGER_AGENT_HOST"] ?? "localhost";
                options.AgentPort = int.Parse(builder.Configuration["JAEGER_AGENT_PORT"] ?? "6831");
            });
    });

// YARP Reverse Proxy
builder.Services.AddReverseProxy()
    .LoadFromConfig(builder.Configuration.GetSection("ReverseProxy"))
    .AddTransforms(builderContext =>
    {
        // Add request ID to all proxied requests
        builderContext.AddRequestHeader("X-Request-ID", context => Guid.NewGuid().ToString());
        
        // Add timestamp
        builderContext.AddRequestHeader("X-Request-Time", context => DateTime.UtcNow.ToString("O"));
    });

var app = builder.Build();

// Configure the HTTP request pipeline
if (app.Environment.IsDevelopment())
{
    app.UseSwagger();
    app.UseSwaggerUI();
}

app.UseSerilogRequestLogging();

app.UseCors("AllowAll");

app.UseAuthentication();
app.UseAuthorization();

// Prometheus metrics endpoint
app.MapPrometheusScrapingEndpoint();

// Health checks
app.MapHealthChecks("/health");

// Controllers
app.MapControllers();

// YARP Reverse Proxy
app.MapReverseProxy();

app.Run();
