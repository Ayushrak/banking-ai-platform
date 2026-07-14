# Banking AI Platform - .NET Microservices

## Architecture

This backend follows a **microservices architecture** with:
- **API Gateway** (YARP) - Single entry point, routing, authentication
- **Shared Library** - Common models, utilities, interfaces
- **Service Layer** - Independent microservices

### Services

1. **API Gateway** (Port 5000)
   - Reverse proxy with YARP
   - JWT authentication
   - Rate limiting
   - Centralized logging & metrics

2. **UPI Service** (Port 5001)
   - UPI payment processing
   - Transaction management
   - VPA validation
   - Payment history

3. **Loan Service** (Port 5002)
   - Loan applications
   - Eligibility checks
   - EMI calculations
   - Document verification

4. **Card Service** (Port 5003)
   - Credit card applications
   - Card comparison
   - Offers & benefits
   - Statement generation

5. **Document Service** (Port 5004)
   - Document upload
   - OCR processing
   - Classification
   - Storage & retrieval

6. **Customer Service** (Port 5005)
   - Chat support
   - Voice interaction
   - Query resolution
   - Escalation management

7. **Notification Service** (Port 5006)
   - Email notifications
   - SMS alerts
   - Push notifications
   - In-app messages

## Tech Stack

- **.NET 8** - Latest LTS version
- **Entity Framework Core** - ORM
- **Dapper** - Performance-critical queries
- **PostgreSQL** - Transactional database
- **Redis** - Caching & sessions
- **MongoDB** - Document storage
- **YARP** - Reverse proxy
- **Serilog** - Structured logging
- **OpenTelemetry** - Observability (FREE)
- **Prometheus** - Metrics (FREE)
- **Jaeger** - Distributed tracing (FREE)

## Getting Started

### Prerequisites
- .NET 8 SDK
- Docker & Docker Compose
- Visual Studio 2022 or VS Code

### Setup

```bash
# 1. Restore dependencies
cd backend
dotnet restore

# 2. Start infrastructure (from root)
cd ..
docker-compose up -d

# 3. Run API Gateway
cd backend/ApiGateway
dotnet run

# 4. Run UPI Service (in new terminal)
cd backend/Services/UpiService
dotnet run

# 5. Access Swagger UI
# API Gateway: http://localhost:5000/swagger
# UPI Service: http://localhost:5001/swagger
```

### Build All Services

```bash
cd backend
dotnet build
```

### Run Tests

```bash
cd backend
dotnet test
```

## Database Migrations

### UPI Service

```bash
cd backend/Services/UpiService

# Create migration
dotnet ef migrations add InitialCreate

# Apply migration
dotnet ef database update
```

## Service Communication

Services communicate via:
1. **Synchronous**: HTTP/REST through API Gateway
2. **Asynchronous**: Message queue (planned with RabbitMQ/Azure Service Bus)
3. **AI Integration**: HTTP calls to Python AI service

## Observability

### Metrics (Prometheus)
- All services expose `/metrics` endpoint
- Prometheus scrapes metrics every 15s
- View at: http://localhost:9090

### Tracing (Jaeger)
- Distributed tracing across all services
- Request flow visualization
- Performance analysis
- View at: http://localhost:16686

### Logging (Serilog)
- Structured JSON logging
- Console + File sinks
- Correlation IDs for request tracking

### Health Checks
- All services expose `/health` endpoint
- Database connectivity checks
- Redis connection checks

## API Documentation

### API Gateway Endpoints

```
GET  /health                           - Health check
GET  /metrics                          - Prometheus metrics
POST /api/v1/upi/*                     - UPI service routes
POST /api/v1/loans/*                   - Loan service routes
POST /api/v1/cards/*                   - Card service routes
POST /api/v1/documents/*               - Document service routes
POST /api/v1/customer-service/*        - Customer service routes
POST /api/v1/ai/*                      - AI service routes
```

### UPI Service Endpoints

```
POST /api/v1/upi/initiate              - Initiate UPI payment
GET  /api/v1/upi/status/{id}           - Get transaction status
POST /api/v1/upi/validate-vpa          - Validate VPA address
GET  /api/v1/upi/history/{userId}      - Get transaction history
```

## Configuration

### appsettings.json

```json
{
  "ConnectionStrings": {
    "DefaultConnection": "Host=localhost;Database=banking_db;Username=banking;Password=banking123"
  },
  "Redis": {
    "ConnectionString": "localhost:6379"
  },
  "JWT": {
    "Secret": "your-secret-key",
    "Issuer": "BankingAIPlatform",
    "Audience": "BankingAPIClients",
    "ExpiryMinutes": 60
  },
  "Jaeger": {
    "AgentHost": "localhost",
    "AgentPort": 6831
  }
}
```

### Environment Variables

```bash
# Database
POSTGRES_URL=Host=localhost;Database=banking_db;Username=banking;Password=banking123

# Redis
REDIS_URL=localhost:6379

# JWT
JWT_SECRET=your-super-secret-key
JWT_ISSUER=BankingAIPlatform
JWT_AUDIENCE=BankingAPIClients

# Observability
JAEGER_AGENT_HOST=localhost
JAEGER_AGENT_PORT=6831

# AI Service
AI_SERVICE_URL=http://localhost:8000
```

## Development Workflow

1. **Create new service**:
   ```bash
   dotnet new webapi -n NewService
   cd NewService
   dotnet add reference ../../Shared/Banking.Shared.csproj
   ```

2. **Add database context**:
   ```csharp
   public class NewServiceDbContext : DbContext
   {
       // Add DbSets here
   }
   ```

3. **Create controllers**:
   ```csharp
   [ApiController]
   [Route("api/v1/newservice")]
   public class NewServiceController : ControllerBase
   {
       // Add endpoints
   }
   ```

4. **Update API Gateway** (appsettings.json):
   ```json
   "ReverseProxy": {
     "Routes": {
       "newservice-route": {
         "ClusterId": "newservice-cluster",
         "Match": { "Path": "/api/v1/newservice/{**catch-all}" }
       }
     },
     "Clusters": {
       "newservice-cluster": {
         "Destinations": {
           "destination1": { "Address": "http://localhost:5007" }
         }
       }
     }
   }
   ```

## Production Deployment

### Docker Build

```bash
# Build API Gateway
cd backend/ApiGateway
docker build -t banking-api-gateway .

# Build UPI Service
cd backend/Services/UpiService
docker build -t banking-upi-service .
```

### Kubernetes Deployment

```bash
kubectl apply -f k8s/backend/
```

## Security

- **JWT Authentication**: All services protected
- **HTTPS**: TLS 1.3 in production
- **Rate Limiting**: Per-client limits
- **Input Validation**: FluentValidation
- **SQL Injection**: Parameterized queries
- **CORS**: Restricted origins
- **Secrets**: Environment variables / Azure Key Vault

## Performance

- **Caching**: Redis for hot data
- **Connection Pooling**: EF Core + Npgsql
- **Async/Await**: Non-blocking I/O
- **Dapper**: For read-heavy operations
- **Database Indexes**: On frequently queried fields

## Monitoring Dashboards

### Grafana Dashboards
1. **Service Health**: Request rates, latencies, errors
2. **Database Performance**: Connection pool, query times
3. **Business Metrics**: Transactions, revenue, user activity

### Alert Rules
- Service down > 1 minute
- Error rate > 5%
- Response time > 2 seconds (p95)
- Database connection pool > 80%

## Cost

**Total Monthly Cost: $0**
- All infrastructure runs locally or on your own servers
- No paid cloud services required
- Open-source monitoring stack (Prometheus, Grafana, Jaeger)

## Next Steps

1. ✅ API Gateway - DONE
2. ✅ UPI Service - DONE
3. ⏳ Loan Service - In Progress
4. ⏳ Card Service - Planned
5. ⏳ Document Service - Planned
6. ⏳ Customer Service - Planned
7. ⏳ Notification Service - Planned

## Support

For issues or questions:
- Check logs in `logs/` directory
- View Jaeger traces for debugging
- Check Prometheus metrics for performance issues
