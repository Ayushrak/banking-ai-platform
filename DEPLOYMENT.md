# Banking AI Platform - Deployment Guide

Complete guide for deploying the production-grade banking application with microservices and AI agents.

---

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Local Development](#local-development)
- [Docker Deployment](#docker-deployment)
- [Kubernetes Deployment](#kubernetes-deployment)
- [Production Deployment](#production-deployment)
- [Environment Configuration](#environment-configuration)
- [Troubleshooting](#troubleshooting)

---

## 🔧 Prerequisites

### Required Software

- **Docker** 24+ & Docker Compose 2.x
- **Kubernetes** 1.28+ (kubectl)
- **Node.js** 18+ (for frontend/mobile)
- **.NET SDK** 8.0+ (for backend)
- **Python** 3.11+ (for AI services)
- **Git**

### Optional (for development)

- **Ollama** (local LLM inference)
- **Helm** 3.x (Kubernetes package manager)
- **k9s** (Kubernetes CLI UI)

---

## 🚀 Local Development

### 1. Clone Repository

```bash
git clone https://github.com/Ayushrak/banking-ai-platform.git
cd banking-ai-platform
```

### 2. Environment Setup

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your API keys
nano .env  # or use any editor
```

Required environment variables:

```bash
# AI Services (Optional but recommended)
NVIDIA_API_KEY=nvapi-xxxxx           # Free from build.nvidia.com
GROQ_API_KEY=gsk_xxxxx               # Free from console.groq.com

# Ollama (for local LLM)
OLLAMA_BASE_URL=http://localhost:11434

# Database passwords (change in production)
POSTGRES_PASSWORD=bankingpass
MONGO_PASSWORD=bankingpass
NEO4J_PASSWORD=bankingpass
```

### 3. Install Ollama (Optional)

```bash
# Linux/Mac
curl -fsSL https://ollama.ai/install.sh | sh

# Windows
# Download from https://ollama.ai/download

# Pull model
ollama pull llama3.1:8b
```

### 4. Run Backend Services

**Option A: Using Docker Compose** (Recommended)

```bash
# Start all databases
docker-compose up -d postgres mongodb redis qdrant neo4j

# Start monitoring (optional)
docker-compose up -d prometheus grafana jaeger
```

**Option B: Manual Setup**

```bash
# PostgreSQL
docker run -d -p 5432:5432 -e POSTGRES_PASSWORD=bankingpass postgres:16-alpine

# MongoDB
docker run -d -p 27017:27017 -e MONGO_INITDB_ROOT_PASSWORD=bankingpass mongo:7

# Redis
docker run -d -p 6379:6379 redis:7-alpine

# Qdrant
docker run -d -p 6333:6333 qdrant/qdrant:latest

# Neo4j
docker run -d -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/bankingpass neo4j:5-community
```

### 5. Run .NET Microservices

```bash
# Terminal 1: API Gateway
cd backend/ApiGateway
dotnet restore
dotnet run

# Terminal 2: UPI Service
cd backend/Services/UpiService
dotnet restore
dotnet run
```

### 6. Run AI Services

```bash
# Create virtual environment
cd ai-services
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Terminal 3: Main AI Service
python main.py

# Terminal 4: RAG Service
python rag_service.py

# Terminal 5: Crew Service
python crew_service.py
```

### 7. Run Frontend

```bash
cd frontend
npm install
npm run dev
# Access at http://localhost:3000
```

### 8. Run Mobile App

```bash
cd mobile
npm install
npm start
# Scan QR with Expo Go app
```

---

## 🐳 Docker Deployment

### Full Stack with Docker Compose

```bash
# Build and start all services
docker-compose up --build

# Or start in detached mode
docker-compose up -d

# View logs
docker-compose logs -f

# Stop all services
docker-compose down

# Stop and remove volumes
docker-compose down -v
```

### Service URLs

| Service | URL | Description |
|---------|-----|-------------|
| API Gateway | http://localhost:5000 | .NET microservices |
| UPI Service | http://localhost:5001 | UPI transactions |
| AI Service | http://localhost:8000 | LangGraph workflows |
| RAG Service | http://localhost:8001 | LlamaIndex RAG |
| Crew Service | http://localhost:8002 | CrewAI multi-agent |
| Frontend | http://localhost:3000 | React web app |
| Prometheus | http://localhost:9090 | Metrics |
| Grafana | http://localhost:3000 | Dashboards (admin/admin) |
| Jaeger | http://localhost:16686 | Tracing |

---

## ☸️ Kubernetes Deployment

### Prerequisites

```bash
# Install kubectl
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"

# Install Helm (optional)
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash

# Verify
kubectl version --client
```

### Deployment Steps

```bash
# 1. Create namespace
kubectl create namespace banking-ai

# 2. Create secrets
kubectl create secret generic banking-secrets \
  --from-literal=postgres-password=bankingpass \
  --from-literal=mongo-password=bankingpass \
  --from-literal=neo4j-password=bankingpass \
  --from-literal=jwt-secret=YourSuperSecretKeyForJWTTokenGeneration123! \
  -n banking-ai

kubectl create secret generic ai-api-keys \
  --from-literal=nvidia-api-key=$NVIDIA_API_KEY \
  --from-literal=groq-api-key=$GROQ_API_KEY \
  -n banking-ai

# 3. Deploy databases
kubectl apply -f k8s/databases/ -n banking-ai

# 4. Wait for databases
kubectl wait --for=condition=ready pod -l app=postgres -n banking-ai --timeout=300s

# 5. Deploy backend services
kubectl apply -f k8s/backend/ -n banking-ai

# 6. Deploy AI services
kubectl apply -f k8s/ai-services/ -n banking-ai

# 7. Deploy frontend
kubectl apply -f k8s/frontend/ -n banking-ai

# 8. Deploy ingress
kubectl apply -f k8s/ingress.yaml -n banking-ai
```

### Verify Deployment

```bash
# Check pods
kubectl get pods -n banking-ai

# Check services
kubectl get svc -n banking-ai

# View logs
kubectl logs -f deployment/api-gateway -n banking-ai

# Port forward for testing
kubectl port-forward svc/api-gateway 5000:80 -n banking-ai
```

---

## 🌐 Production Deployment

### Cloud Provider Options

#### AWS (EKS)

```bash
# Install eksctl
curl --silent --location "https://github.com/weaveworks/eksctl/releases/latest/download/eksctl_$(uname -s)_amd64.tar.gz" | tar xz -C /tmp
sudo mv /tmp/eksctl /usr/local/bin

# Create cluster
eksctl create cluster \
  --name banking-ai-cluster \
  --region us-east-1 \
  --nodes 3 \
  --node-type t3.medium

# Deploy
kubectl apply -f k8s/ -n banking-ai
```

#### Azure (AKS)

```bash
# Create resource group
az group create --name banking-ai-rg --location eastus

# Create cluster
az aks create \
  --resource-group banking-ai-rg \
  --name banking-ai-cluster \
  --node-count 3 \
  --node-vm-size Standard_DS2_v2 \
  --enable-addons monitoring

# Get credentials
az aks get-credentials --resource-group banking-ai-rg --name banking-ai-cluster

# Deploy
kubectl apply -f k8s/ -n banking-ai
```

#### GCP (GKE)

```bash
# Create cluster
gcloud container clusters create banking-ai-cluster \
  --num-nodes=3 \
  --machine-type=n1-standard-2 \
  --zone=us-central1-a

# Get credentials
gcloud container clusters get-credentials banking-ai-cluster --zone=us-central1-a

# Deploy
kubectl apply -f k8s/ -n banking-ai
```

### Production Checklist

- [ ] Use production-grade secrets management (AWS Secrets Manager, Azure Key Vault, GCP Secret Manager)
- [ ] Enable HTTPS with TLS certificates (Let's Encrypt, cert-manager)
- [ ] Configure horizontal pod autoscaling (HPA)
- [ ] Set up persistent volumes for databases
- [ ] Configure backups for databases
- [ ] Enable monitoring and alerting
- [ ] Set resource limits and requests
- [ ] Configure network policies
- [ ] Enable pod security policies
- [ ] Set up CI/CD pipeline (GitHub Actions, GitLab CI)

---

## ⚙️ Environment Configuration

### Development (.env)

```bash
ASPNETCORE_ENVIRONMENT=Development
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
OLLAMA_BASE_URL=http://localhost:11434
LOG_LEVEL=Debug
```

### Production (.env.production)

```bash
ASPNETCORE_ENVIRONMENT=Production
POSTGRES_HOST=prod-postgres.example.com
POSTGRES_PORT=5432
OLLAMA_BASE_URL=https://ollama-api.example.com
LOG_LEVEL=Warning
ENABLE_HTTPS=true
```

---

## 🐛 Troubleshooting

### Common Issues

**Issue**: Services can't connect to databases  
**Solution**: Check network connectivity, verify connection strings, ensure databases are running

```bash
# Test PostgreSQL
docker exec -it banking-postgres psql -U bankinguser -d bankingdb

# Test Redis
docker exec -it banking-redis redis-cli ping

# Test MongoDB
docker exec -it banking-mongo mongosh --username bankinguser
```

**Issue**: AI services fail to start  
**Solution**: Verify API keys, check Ollama is running, ensure Qdrant is accessible

```bash
# Test Ollama
curl http://localhost:11434/api/tags

# Test Qdrant
curl http://localhost:6333/health
```

**Issue**: Frontend can't reach backend  
**Solution**: Check CORS settings, verify API URLs, check network policies

```bash
# Test API Gateway
curl http://localhost:5000/health

# Check logs
kubectl logs -f deployment/api-gateway -n banking-ai
```

### Performance Issues

```bash
# Check resource usage
kubectl top pods -n banking-ai
kubectl top nodes

# Increase replicas
kubectl scale deployment/api-gateway --replicas=3 -n banking-ai

# Check HPA
kubectl get hpa -n banking-ai
```

---

## 📊 Monitoring

### Prometheus Queries

```promql
# Request rate
rate(http_requests_total[5m])

# Error rate
rate(http_requests_total{status=~"5.."}[5m])

# Response time (95th percentile)
histogram_quantile(0.95, rate(http_request_duration_seconds_bucket[5m]))
```

### Grafana Dashboards

- **Banking Overview**: Request rates, response times, error rates
- **AI Agents Performance**: LLM usage, vector search, embedding performance
- **Database Metrics**: Connection pools, query performance, disk usage

Access: http://localhost:3000 (admin/admin)

---

## 🔒 Security

### Production Hardening

1. **Secrets Management**
```bash
# Use Kubernetes secrets
kubectl create secret generic db-credentials \
  --from-literal=password=$(openssl rand -base64 32)
```

2. **Network Policies**
```bash
kubectl apply -f k8s/network-policies.yaml
```

3. **Pod Security**
```bash
kubectl apply -f k8s/pod-security-policy.yaml
```

4. **TLS/SSL**
```bash
# Install cert-manager
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.13.0/cert-manager.yaml

# Create certificate
kubectl apply -f k8s/certificate.yaml
```

---

## 💰 Cost Optimization

### Free Tier Usage

- **Backend**: Self-hosted (Docker/K8s) = **$0/month**
- **AI Services**: Ollama (local) + Groq (free tier) = **$0/month**
- **Databases**: Self-hosted (PostgreSQL, Qdrant, Neo4j) = **$0/month**
- **Monitoring**: Self-hosted (Prometheus, Grafana) = **$0/month**

### Cloud Costs (estimate)

- **AWS EKS**: ~$150/month (3 t3.medium nodes)
- **Azure AKS**: ~$150/month (3 Standard_DS2_v2 nodes)
- **GCP GKE**: ~$150/month (3 n1-standard-2 nodes)

---

## 📚 Additional Resources

- [Architecture Documentation](./docs/ARCHITECTURE.md)
- [FREE Stack Guide](./docs/FREE_OPEN_SOURCE_STACK.md)
- [Backend README](./backend/README.md)
- [Frontend README](./frontend/README.md)
- [Mobile README](./mobile/README.md)
- [AI Services README](./ai-services/README.md)

---

**Need help? Create an issue on GitHub or check the troubleshooting section above.**

**Built with ❤️ using 100% FREE stack - Deploy anywhere, run at $0/month!**
