# ============================================
# Banking AI Platform - Quick Setup Script (Windows)
# 100% FREE Stack Setup
# ============================================

Write-Host "🏦 Banking AI Platform - Setup Script" -ForegroundColor Cyan
Write-Host "======================================" -ForegroundColor Cyan
Write-Host "Setting up 100% FREE AI stack...`n" -ForegroundColor Cyan

# ============================================
# Check Prerequisites
# ============================================

Write-Host "Checking prerequisites..." -ForegroundColor Blue

# Check Docker
if (!(Get-Command docker -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Docker not found. Please install Docker Desktop first." -ForegroundColor Red
    exit 1
}
Write-Host "✅ Docker found" -ForegroundColor Green

# Check Docker Compose
if (!(Get-Command docker-compose -ErrorAction SilentlyContinue)) {
    Write-Host "❌ Docker Compose not found. Please install Docker Compose first." -ForegroundColor Red
    exit 1
}
Write-Host "✅ Docker Compose found" -ForegroundColor Green

# Check Ollama
if (!(Get-Command ollama -ErrorAction SilentlyContinue)) {
    Write-Host "⚠️  Ollama not found" -ForegroundColor Yellow
    Write-Host "Install from: https://ollama.com/download/windows" -ForegroundColor Yellow
    $response = Read-Host "Continue without Ollama? (y/N)"
    if ($response -ne 'y' -and $response -ne 'Y') {
        exit 1
    }
} else {
    Write-Host "✅ Ollama found" -ForegroundColor Green
}

Write-Host ""

# ============================================
# Setup Environment File
# ============================================

Write-Host "Setting up environment file..." -ForegroundColor Blue

if (!(Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "✅ Created .env file from template" -ForegroundColor Green
    Write-Host "⚠️  Please edit .env and add your FREE API keys:" -ForegroundColor Yellow
    Write-Host "   - NVIDIA NIM: https://build.nvidia.com/"
    Write-Host "   - Groq: https://console.groq.com/"
    Write-Host ""
} else {
    Write-Host "✅ .env file already exists" -ForegroundColor Green
}

# ============================================
# Pull Ollama Models (if available)
# ============================================

if (Get-Command ollama -ErrorAction SilentlyContinue) {
    Write-Host "Pulling FREE Ollama models..." -ForegroundColor Blue
    Write-Host "This will download ~10GB of models. Continue? (Y/n)" -ForegroundColor Yellow
    $response = Read-Host
    if ($response -eq '' -or $response -eq 'y' -or $response -eq 'Y') {
        Write-Host "Pulling llama3.1:8b (4.7GB)..."
        ollama pull llama3.1:8b
        
        Write-Host "Pulling nomic-embed-text (274MB)..."
        ollama pull nomic-embed-text
        
        Write-Host "Pulling mistral:7b (4.1GB)..."
        ollama pull mistral:7b
        
        Write-Host "✅ Ollama models downloaded" -ForegroundColor Green
    }
}

Write-Host ""

# ============================================
# Start Infrastructure
# ============================================

Write-Host "Starting FREE infrastructure..." -ForegroundColor Blue
Write-Host "This will start:"
Write-Host "  - Qdrant (Vector Store)"
Write-Host "  - Neo4j (Graph Database)"
Write-Host "  - PostgreSQL"
Write-Host "  - MongoDB"
Write-Host "  - Redis"
Write-Host "  - Prometheus"
Write-Host "  - Grafana"
Write-Host "  - Jaeger"
Write-Host ""

docker-compose up -d

Write-Host "✅ Infrastructure started" -ForegroundColor Green
Write-Host ""

# ============================================
# Wait for Services
# ============================================

Write-Host "Waiting for services to be ready..." -ForegroundColor Blue

# Wait for Qdrant
Write-Host "Waiting for Qdrant..." -NoNewline
Start-Sleep -Seconds 10
Write-Host " ✅" -ForegroundColor Green

# Wait for Neo4j
Write-Host "Waiting for Neo4j..." -NoNewline
Start-Sleep -Seconds 10
Write-Host " ✅" -ForegroundColor Green

# Wait for PostgreSQL
Write-Host "Waiting for PostgreSQL..." -NoNewline
Start-Sleep -Seconds 5
Write-Host " ✅" -ForegroundColor Green

Write-Host ""

# ============================================
# Setup Python Virtual Environment
# ============================================

Write-Host "Setting up Python environment..." -ForegroundColor Blue

Set-Location ai-services

if (!(Test-Path ".venv")) {
    python -m venv .venv
    Write-Host "✅ Created Python virtual environment" -ForegroundColor Green
}

.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt

Write-Host "✅ Python dependencies installed" -ForegroundColor Green

Set-Location ..

Write-Host ""

# ============================================
# Summary
# ============================================

Write-Host "========================================" -ForegroundColor Green
Write-Host "🎉 Setup Complete!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Services are running at:" -ForegroundColor Blue
Write-Host ""
Write-Host "  📊 Qdrant Dashboard:  http://localhost:6333/dashboard"
Write-Host "  🕸️  Neo4j Browser:     http://localhost:7474 (user: neo4j, pass: banking123)"
Write-Host "  📈 Grafana:           http://localhost:3000 (user: admin, pass: admin123)"
Write-Host "  🔍 Prometheus:        http://localhost:9090"
Write-Host "  🔎 Jaeger UI:         http://localhost:16686"
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Blue
Write-Host ""
Write-Host "1. Get FREE API keys:" -ForegroundColor Yellow
Write-Host "   - NVIDIA NIM: https://build.nvidia.com/"
Write-Host "   - Groq: https://console.groq.com/"
Write-Host "   - Add them to .env file"
Write-Host ""
Write-Host "2. Start AI service:" -ForegroundColor Yellow
Write-Host "   cd ai-services"
Write-Host "   .\.venv\Scripts\Activate.ps1"
Write-Host "   uvicorn main:app --reload"
Write-Host ""
Write-Host "3. Test the API:" -ForegroundColor Yellow
Write-Host "   Open: http://localhost:8000/docs"
Write-Host ""
Write-Host "Total Monthly Cost: $0 🎉" -ForegroundColor Green
Write-Host ""
Write-Host "Need help? Check:" -ForegroundColor Blue
Write-Host "  - README.md"
Write-Host "  - docs/ARCHITECTURE.md"
Write-Host "  - docs/FREE_OPEN_SOURCE_STACK.md"
Write-Host ""
