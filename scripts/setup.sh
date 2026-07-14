#!/bin/bash

# ============================================
# Banking AI Platform - Quick Setup Script
# 100% FREE Stack Setup
# ============================================

set -e  # Exit on error

echo "🏦 Banking AI Platform - Setup Script"
echo "======================================"
echo "Setting up 100% FREE AI stack..."
echo ""

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# ============================================
# Check Prerequisites
# ============================================

echo -e "${BLUE}Checking prerequisites...${NC}"

# Check Docker
if ! command -v docker &> /dev/null; then
    echo -e "${RED}❌ Docker not found. Please install Docker first.${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Docker found${NC}"

# Check Docker Compose
if ! command -v docker-compose &> /dev/null; then
    echo -e "${RED}❌ Docker Compose not found. Please install Docker Compose first.${NC}"
    exit 1
fi
echo -e "${GREEN}✅ Docker Compose found${NC}"

# Check Ollama
if ! command -v ollama &> /dev/null; then
    echo -e "${YELLOW}⚠️  Ollama not found${NC}"
    echo -e "${YELLOW}Install from: https://ollama.com/${NC}"
    read -p "Continue without Ollama? (y/N) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
else
    echo -e "${GREEN}✅ Ollama found${NC}"
fi

echo ""

# ============================================
# Setup Environment File
# ============================================

echo -e "${BLUE}Setting up environment file...${NC}"

if [ ! -f .env ]; then
    cp .env.example .env
    echo -e "${GREEN}✅ Created .env file from template${NC}"
    echo -e "${YELLOW}⚠️  Please edit .env and add your FREE API keys:${NC}"
    echo -e "   - NVIDIA NIM: https://build.nvidia.com/"
    echo -e "   - Groq: https://console.groq.com/"
    echo ""
else
    echo -e "${GREEN}✅ .env file already exists${NC}"
fi

# ============================================
# Pull Ollama Models (if available)
# ============================================

if command -v ollama &> /dev/null; then
    echo -e "${BLUE}Pulling FREE Ollama models...${NC}"
    echo -e "${YELLOW}This will download ~10GB of models. Continue? (Y/n)${NC}"
    read -p "" -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]] || [[ -z $REPLY ]]; then
        echo "Pulling llama3.1:8b (4.7GB)..."
        ollama pull llama3.1:8b
        
        echo "Pulling nomic-embed-text (274MB)..."
        ollama pull nomic-embed-text
        
        echo "Pulling mistral:7b (4.1GB)..."
        ollama pull mistral:7b
        
        echo -e "${GREEN}✅ Ollama models downloaded${NC}"
    fi
fi

echo ""

# ============================================
# Start Infrastructure
# ============================================

echo -e "${BLUE}Starting FREE infrastructure...${NC}"
echo "This will start:"
echo "  - Qdrant (Vector Store)"
echo "  - Neo4j (Graph Database)"
echo "  - PostgreSQL"
echo "  - MongoDB"
echo "  - Redis"
echo "  - Prometheus"
echo "  - Grafana"
echo "  - Jaeger"
echo ""

docker-compose up -d

echo -e "${GREEN}✅ Infrastructure started${NC}"
echo ""

# ============================================
# Wait for Services
# ============================================

echo -e "${BLUE}Waiting for services to be ready...${NC}"

# Wait for Qdrant
echo -n "Waiting for Qdrant..."
until curl -s http://localhost:6333/health > /dev/null 2>&1; do
    echo -n "."
    sleep 2
done
echo -e " ${GREEN}✅${NC}"

# Wait for Neo4j
echo -n "Waiting for Neo4j..."
sleep 10
echo -e " ${GREEN}✅${NC}"

# Wait for PostgreSQL
echo -n "Waiting for PostgreSQL..."
sleep 5
echo -e " ${GREEN}✅${NC}"

echo ""

# ============================================
# Setup Python Virtual Environment
# ============================================

echo -e "${BLUE}Setting up Python environment...${NC}"

cd ai-services

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo -e "${GREEN}✅ Created Python virtual environment${NC}"
fi

source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt

echo -e "${GREEN}✅ Python dependencies installed${NC}"

cd ..

echo ""

# ============================================
# Summary
# ============================================

echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}🎉 Setup Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo -e "${BLUE}Services are running at:${NC}"
echo ""
echo -e "  📊 Qdrant Dashboard:  http://localhost:6333/dashboard"
echo -e "  🕸️  Neo4j Browser:     http://localhost:7474 (user: neo4j, pass: banking123)"
echo -e "  📈 Grafana:           http://localhost:3000 (user: admin, pass: admin123)"
echo -e "  🔍 Prometheus:        http://localhost:9090"
echo -e "  🔎 Jaeger UI:         http://localhost:16686"
echo ""
echo -e "${BLUE}Next steps:${NC}"
echo ""
echo -e "1. ${YELLOW}Get FREE API keys:${NC}"
echo -e "   - NVIDIA NIM: https://build.nvidia.com/"
echo -e "   - Groq: https://console.groq.com/"
echo -e "   - Add them to .env file"
echo ""
echo -e "2. ${YELLOW}Start AI service:${NC}"
echo -e "   cd ai-services"
echo -e "   source .venv/bin/activate"
echo -e "   uvicorn main:app --reload"
echo ""
echo -e "3. ${YELLOW}Test the API:${NC}"
echo -e "   Open: http://localhost:8000/docs"
echo ""
echo -e "${GREEN}Total Monthly Cost: \$0 🎉${NC}"
echo ""
echo -e "${BLUE}Need help? Check:${NC}"
echo -e "  - README.md"
echo -e "  - docs/ARCHITECTURE.md"
echo -e "  - docs/FREE_OPEN_SOURCE_STACK.md"
echo ""
