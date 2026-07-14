# 🏦 Banking AI Platform - Production Grade (100% FREE Stack)

A comprehensive production-ready banking platform with AI agents, microservices, and full observability - using **completely FREE and open-source** components.

## 🎯 Key Features

- **Multi-Agent AI**: Document processing, customer service, loan analysis, bank comparison
- **.NET Microservices**: UPI, Loans, Cards, Documents, Authentication, Notifications
- **React Frontend**: Customer portal, manager dashboard, AI chat interface
- **React Native Mobile**: Real-time news, banking services, multilingual support
- **100% FREE Stack**: Ollama, NVIDIA NIM, Groq, Qdrant, Neo4j Community
- **Full Monitoring**: Prometheus, Grafana, Jaeger (all open source)

## 💰 Cost: $0/month

| Component | Solution | Monthly Cost |
|-----------|----------|--------------|
| LLM | Ollama (local) + Groq (cloud) | **$0** |
| Embeddings | NVIDIA NIM + Sentence Transformers | **$0** |
| Vector Store | Qdrant (self-hosted) | **$0** |
| Graph Database | Neo4j Community | **$0** |
| Monitoring | Prometheus + Grafana + Jaeger | **$0** |
| **Total** | **Enterprise-Grade Platform** | **$0** |

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- Docker & Docker Compose
- Python 3.11+
- .NET 8 SDK
- Node.js 18+
- Ollama (for local LLMs)

### Step 1: Install Ollama

```bash
# Windows: Download from https://ollama.com/download/windows
# Linux/Mac:
curl -fsSL https://ollama.com/install.sh | sh

# Pull models (one-time, ~10GB total)
ollama pull llama3.1:8b
ollama pull nomic-embed-text
ollama pull mistral:7b
```

### Step 2: Get FREE API Keys (Optional but Recommended)

```bash
# NVIDIA NIM (for embeddings) - FREE
# Visit: https://build.nvidia.com/
# Sign up → Get API Key (no credit card)

# Groq (for fast cloud inference) - FREE  
# Visit: https://console.groq.com/
# Sign up → Get API Key (14,400 requests/day free)
```

### Step 3: Configure Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env and add your FREE API keys
# NVIDIA_API_KEY=nvapi-xxxxx (optional)
# GROQ_API_KEY=gsk_xxxxx (optional)
```

### Step 4: Start Infrastructure

```bash
# Start all FREE databases and monitoring
docker-compose up -d

# Verify services
docker ps
```

### Step 5: Access Services

- **Qdrant Dashboard**: http://localhost:6333/dashboard
- **Neo4j Browser**: http://localhost:7474 (user: neo4j, pass: banking123)
- **Grafana**: http://localhost:3000 (user: admin, pass: admin123)
- **Prometheus**: http://localhost:9090
- **Jaeger UI**: http://localhost:16686

## 📁 Project Structure

```
banking_ai_platform/
├── ai-services/                 # Python AI Orchestration
│   ├── agents/                  # LangGraph workflows
│   │   ├── document_processor.py
│   │   ├── customer_service.py
│   │   ├── loan_analyzer.py
│   │   └── bank_comparator.py
│   ├── config/
│   │   └── free_ai_config.py    # FREE stack configuration
│   ├── main.py
│   └── requirements.txt
├── backend/                     # .NET Microservices
│   ├── ApiGateway/
│   ├── Services/
│   │   ├── UpiService/
│   │   ├── LoanService/
│   │   ├── CardService/
│   │   ├── DocumentService/
│   │   ├── CustomerService/
│   │   └── NotificationService/
│   └── Shared/
├── frontend/                    # React Web App
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
├── mobile/                      # React Native App
│   ├── src/
│   └── package.json
├── infrastructure/              # Monitoring & Config
│   ├── prometheus/
│   ├── grafana/
│   └── postgres/
├── docs/                        # Documentation
│   ├── ARCHITECTURE.md
│   └── FREE_OPEN_SOURCE_STACK.md
├── docker-compose.yml
└── README.md
```

## 🤖 AI Agent Workflows

### 1. Document Processing Agent (LangGraph + LlamaIndex)
- OCR & text extraction
- Document classification
- Information extraction
- Vector indexing

### 2. Customer Service Agent (LangChain + Voice)
- Text & voice interaction
- Context-aware responses
- Multilingual support
- Escalation to human

### 3. Loan Analysis Agent (CrewAI)
- Multi-agent collaboration
- Document verification
- Eligibility checking
- Risk assessment

### 4. Bank Comparison Agent (Web Scraping + RAG)
- Product comparison
- Rate analysis
- Subsidy information
- Personalized recommendations

## 🔧 Technology Stack

### Backend (.NET 8)
- ASP.NET Core Web API
- Entity Framework Core
- Dapper (for performance)
- MassTransit (messaging)
- SignalR (real-time)

### AI Services (Python 3.11)
- **LangChain**: Tool integration
- **LangGraph**: Multi-step workflows
- **LlamaIndex**: RAG & document indexing
- **CrewAI**: Multi-agent orchestration
- **FastAPI**: REST API

### FREE AI Infrastructure
- **Ollama**: Local LLMs (Llama 3.1, Mistral)
- **NVIDIA NIM**: FREE embeddings API
- **Groq**: FREE fast inference
- **Qdrant**: Vector store (open source)
- **Neo4j Community**: Graph database

### Frontend
- **React 18** + TypeScript
- **Redux Toolkit** + RTK Query
- **Material-UI** or Ant Design
- **Socket.io** (real-time)
- **Recharts** (visualizations)

### Mobile
- **React Native** + TypeScript
- **React Navigation**
- **Redux Toolkit**
- **React Native Paper**

### Monitoring (100% Free)
- **Prometheus**: Metrics
- **Grafana**: Dashboards
- **Jaeger**: Distributed tracing
- **ELK Stack**: Logging (optional)

## 🏗️ Development Workflow

### 1. AI Services Development

```bash
cd ai-services
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

### 2. .NET Services Development

```bash
cd backend/Services/UpiService
dotnet restore
dotnet run
```

### 3. Frontend Development

```bash
cd frontend
npm install
npm run dev
```

### 4. Mobile Development

```bash
cd mobile
npm install
npx expo start
```

## 📊 Monitoring & Observability

### Grafana Dashboards
- Banking Operations Dashboard
- AI Agent Performance
- Infrastructure Health
- Business KPIs

### Prometheus Metrics
- API request rates & latency
- Database connections
- AI agent execution time
- LLM token usage
- Cache hit rates

### Jaeger Tracing
- End-to-end request tracing
- Service dependencies
- Performance bottlenecks
- Error tracking

## 🔐 Security

- JWT authentication
- Role-based access control (RBAC)
- Rate limiting
- Input validation
- Secrets management
- Audit logging
- AI prompt injection protection

## 🌐 API Endpoints

### Banking Services
```
POST   /api/v1/upi/initiate
GET    /api/v1/upi/status/{id}
POST   /api/v1/loans/apply
GET    /api/v1/loans/eligibility
POST   /api/v1/cards/apply
GET    /api/v1/cards/compare
POST   /api/v1/documents/upload
```

### AI Services
```
POST   /api/v1/ai/chat
POST   /api/v1/ai/voice
POST   /api/v1/ai/document-analyze
POST   /api/v1/ai/bank-compare
GET    /api/v1/ai/personalized-news
```

## 📈 Scalability

- Horizontal scaling of microservices
- Qdrant clustering for vector search
- Neo4j clustering (if needed)
- Redis Cluster for caching
- Load balancing with YARP
- Kubernetes deployment ready

## 🧪 Testing

```bash
# AI Services
cd ai-services
pytest tests/

# .NET Services
cd backend/Services/UpiService
dotnet test

# Frontend
cd frontend
npm test

# E2E Tests
cd tests
npm run test:e2e
```

## 🚢 Deployment

### Docker Compose (Development)
```bash
docker-compose up -d
```

### Kubernetes (Production)
```bash
kubectl apply -f k8s/
```

## 📖 Documentation

- [Architecture Overview](docs/ARCHITECTURE.md)
- [FREE Stack Guide](docs/FREE_OPEN_SOURCE_STACK.md)
- [API Documentation](docs/API.md)
- [Deployment Guide](docs/DEPLOYMENT.md)

## 🤝 Contributing

This is a learning/demo project. Feel free to:
- Fork and experiment
- Suggest improvements
- Report issues
- Add features

## 📄 License

MIT License - Free to use, modify, and distribute

## 🙏 Acknowledgments

- **Ollama** - Local LLM runtime
- **NVIDIA** - FREE NIM API
- **Groq** - FREE fast inference
- **Qdrant** - Open source vector DB
- **Neo4j** - Community edition
- **LangChain/LangGraph** - AI frameworks
- **LlamaIndex** - RAG framework
- **CrewAI** - Multi-agent framework

---

**Built with 💙 using 100% FREE & Open Source technologies**

**Total Monthly Cost: $0 | Production-Ready: ✅ | Scalable: ✅**
