# Banking AI Platform - Infrastructure & Monitoring

## 100% FREE Observability Stack

Complete production-grade monitoring with **zero monthly costs**:
- ✅ **Prometheus** - Metrics collection & alerting
- ✅ **Grafana** - Beautiful dashboards & visualization
- ✅ **Jaeger** - Distributed tracing
- ✅ **ALL OPEN SOURCE - $0/month**

---

## 📊 What We Monitor

### Application Metrics
- Request rate, latency, errors (RED metrics)
- Service availability & health
- API endpoint performance
- Business KPIs (transactions, revenue)

### AI/ML Metrics
- LLM response times by provider
- Token usage tracking
- Embedding generation performance
- Vector search latency
- AI agent success rates

### Infrastructure Metrics
- CPU, memory, disk usage
- Network I/O
- Container resource usage
- Database connections
- Cache hit rates

### Business Metrics
- UPI transactions (success/failure)
- Loan applications
- Document processing queue
- Customer service queries
- Real cost savings (FREE stack!)

---

## 🚀 Quick Start

### 1. Start Monitoring Stack

```bash
# Start all services (from project root)
docker-compose up -d

# Verify services
docker ps | grep -E "prometheus|grafana|jaeger"
```

### 2. Access Dashboards

- **Prometheus**: http://localhost:9090
  - Query metrics
  - View targets
  - Check alerts

- **Grafana**: http://localhost:3000
  - Username: `admin`
  - Password: `admin123`
  - Pre-configured dashboards

- **Jaeger**: http://localhost:16686
  - Distributed tracing UI
  - Service dependency graph
  - Trace search

---

## 📈 Grafana Dashboards

### 1. Banking Platform Overview
**Path**: Dashboards → Banking AI Platform → Banking Platform - Overview

**Panels**:
- Total API requests (all services)
- Response time percentiles (p50, p95, p99)
- Error rates by service
- Service health status
- UPI transaction rate
- AI agent query rate
- Database connection pool usage
- Redis cache hit rate

**Use Cases**:
- Quick health check of entire platform
- Identify performance bottlenecks
- Monitor business metrics

### 2. AI Agents Performance
**Path**: Dashboards → Banking AI Platform → AI Agents - Performance & Usage

**Panels**:
- LLM provider usage (Ollama vs Groq vs NVIDIA)
- LLM response times by provider
- Embedding generation time
- Vector search performance
- Total tokens used (hourly/daily)
- AI agent success rate
- Document processing queue
- Cost savings banner ($0/month!)

**Use Cases**:
- Monitor AI performance
- Track token usage
- Identify slow LLM responses
- Optimize provider selection

### 3. Database Performance (Coming Soon)
- Query performance
- Connection pool metrics
- Slow query log
- Table sizes

### 4. Infrastructure Health (Coming Soon)
- CPU/Memory/Disk per node
- Container resource usage
- Network I/O
- System load

---

## 🔔 Alert Rules

### Service Availability
- ⚠️ **ServiceDown**: Service unreachable for >1 min
- ⚠️ **HighErrorRate**: Error rate >5% for 5 min
- 🚨 **CriticalErrorRate**: Error rate >10% for 2 min

### Performance
- ⚠️ **HighResponseTime**: P95 >2s for 5 min
- 🚨 **CriticalResponseTime**: P95 >5s for 2 min

### Database
- ⚠️ **DatabaseConnectionPoolHigh**: >80% pool usage
- 🚨 **DatabaseConnectionPoolCritical**: >95% pool usage
- ⚠️ **SlowDatabaseQueries**: P95 query time >1s

### AI/ML
- ⚠️ **HighLLMResponseTime**: P95 >10s
- 🚨 **LLMProviderDown**: Provider failure rate >50%
- ⚠️ **HighTokenUsage**: >1M tokens/hour
- ⚠️ **VectorSearchSlow**: P95 >1s

### Business
- ⚠️ **UPITransactionsDrop**: <10 transactions/min
- 🚨 **HighUPIFailureRate**: Failure rate >10%

### Infrastructure
- ⚠️ **HighCPUUsage**: >80% CPU for 5 min
- ⚠️ **HighMemoryUsage**: >85% memory
- ⚠️ **DiskSpaceLow**: <15% free space
- 🚨 **RedisDown**: Redis unavailable
- 🚨 **QdrantDown**: Vector store unavailable

---

## 📊 Custom Metrics

### Adding Metrics to .NET Services

```csharp
using Prometheus;

// Counter
private static readonly Counter TransactionCounter = Metrics.CreateCounter(
    "upi_transactions_total",
    "Total UPI transactions",
    new CounterConfiguration { LabelNames = new[] { "status" } }
);

// Usage
TransactionCounter.WithLabels("completed").Inc();

// Histogram
private static readonly Histogram ResponseTime = Metrics.CreateHistogram(
    "api_response_duration_seconds",
    "API response time",
    new HistogramConfiguration { LabelNames = new[] { "endpoint", "method" } }
);

// Usage
using (ResponseTime.WithLabels("/api/v1/upi/initiate", "POST").NewTimer())
{
    // Your code here
}

// Gauge
private static readonly Gauge ActiveConnections = Metrics.CreateGauge(
    "database_connections_active",
    "Active database connections"
);

// Usage
ActiveConnections.Set(pool.ActiveConnections);
```

### Adding Metrics to Python/FastAPI

```python
from prometheus_client import Counter, Histogram, Gauge

# Counter
llm_requests = Counter(
    'llm_requests_total',
    'Total LLM requests',
    ['provider', 'status']
)

# Usage
llm_requests.labels(provider='ollama', status='success').inc()

# Histogram
llm_response_time = Histogram(
    'llm_response_duration_seconds',
    'LLM response time',
    ['provider']
)

# Usage
with llm_response_time.labels(provider='groq').time():
    response = llm.invoke(prompt)

# Gauge
queue_size = Gauge(
    'document_processing_queue_size',
    'Documents in processing queue'
)

# Usage
queue_size.set(len(processing_queue))
```

---

## 🔍 Distributed Tracing with Jaeger

### View Traces

1. Open Jaeger UI: http://localhost:16686
2. Select service from dropdown
3. Click "Find Traces"
4. Click on a trace to see details

### Trace Structure

```
API Gateway (50ms)
├── UPI Service (30ms)
│   ├── Database Query (10ms)
│   └── Redis Cache (2ms)
└── AI Service (200ms)
    ├── LLM Call (180ms)
    └── Vector Search (20ms)
```

### Key Insights
- Identify slowest operations
- Find bottlenecks across services
- Debug distributed failures
- Optimize request flow

---

## 🎯 PromQL Query Examples

### Request Rate
```promql
# Requests per second by service
rate(http_requests_total[5m])

# Total requests across all services
sum(rate(http_requests_total[5m]))
```

### Error Rate
```promql
# Error percentage by service
sum(rate(http_requests_total{status=~"5.."}[5m])) by (service) 
/ sum(rate(http_requests_total[5m])) by (service) * 100
```

### Latency
```promql
# P95 response time
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))

# P99 response time
histogram_quantile(0.99, rate(http_request_duration_seconds_bucket[5m]))
```

### AI Metrics
```promql
# LLM requests by provider
sum(llm_requests_total) by (provider)

# Average tokens per request
rate(llm_tokens_total[5m]) / rate(llm_requests_total[5m])

# Vector search P95 time
histogram_quantile(0.95, rate(vector_search_duration_seconds_bucket[5m]))
```

### Business Metrics
```promql
# UPI transactions per minute
sum(rate(upi_transactions_total[1m])) * 60

# UPI success rate
sum(rate(upi_transactions_total{status="completed"}[5m])) 
/ sum(rate(upi_transactions_total[5m])) * 100
```

---

## 🔧 Configuration Files

### Prometheus
- **prometheus.yml**: Main configuration
  - Scrape configs for all services
  - 15s scrape interval
  - Alert rule files

- **alerts/banking-alerts.yml**: Alert rules
  - Service availability
  - Performance thresholds
  - Business metrics

### Grafana
- **datasources/datasources.yml**: Auto-provisioning
  - Prometheus datasource
  - Jaeger datasource
  - PostgreSQL datasource

- **dashboards/**: Pre-built dashboards
  - banking-overview.json
  - ai-agents-performance.json

---

## 🚨 Troubleshooting

### Prometheus Not Scraping

```bash
# Check targets
curl http://localhost:9090/api/v1/targets

# Check if service exposes /metrics
curl http://localhost:5001/metrics
```

### Grafana No Data

1. Check datasource: Configuration → Data Sources → Prometheus
2. Click "Save & Test"
3. Verify Prometheus is reachable: http://prometheus:9090

### Jaeger No Traces

```bash
# Check if services are configured with Jaeger agent
docker logs banking-upi-service | grep jaeger

# Verify Jaeger agent port
curl http://localhost:16686/api/services
```

### Missing Metrics

1. Check if service is exposing Prometheus endpoint
2. Verify scrape config in prometheus.yml
3. Check service logs for errors
4. Restart Prometheus: `docker-compose restart prometheus`

---

## 📦 Adding New Service to Monitoring

### 1. Add Scrape Config (prometheus.yml)

```yaml
scrape_configs:
  - job_name: 'new-service'
    metrics_path: '/metrics'
    static_configs:
      - targets: ['host.docker.internal:5010']
        labels:
          service: 'new-service'
          type: 'dotnet'
```

### 2. Restart Prometheus

```bash
docker-compose restart prometheus
```

### 3. Verify in Prometheus

http://localhost:9090/targets

---

## 💰 Cost Analysis

### Paid Monitoring (Typical Enterprise)
- Datadog: $15-50/host/month = **$500-2000/month**
- New Relic: $25-100/host/month = **$800-3000/month**
- Dynatrace: $69/host/month = **$2000+/month**

### Our Stack (Open Source)
- Prometheus: **$0/month**
- Grafana: **$0/month**
- Jaeger: **$0/month**
- **Total: $0/month** 🎉

### Annual Savings
**$6,000 - $36,000/year** compared to paid solutions!

---

## 📚 Resources

### Documentation
- [Prometheus Docs](https://prometheus.io/docs/)
- [Grafana Docs](https://grafana.com/docs/)
- [Jaeger Docs](https://www.jaegertracing.io/docs/)
- [PromQL Guide](https://prometheus.io/docs/prometheus/latest/querying/basics/)

### Dashboards
- [Grafana Dashboard Library](https://grafana.com/grafana/dashboards/)
- Community dashboards for .NET, PostgreSQL, Redis

---

**Complete observability for $0/month. Production-ready. Open source. 🚀**
