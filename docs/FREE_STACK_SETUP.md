# FREE Stack Setup Guide - Banking AI Platform

## Complete 100% FREE Technology Stack

This guide walks you through setting up a production-grade banking AI platform using entirely FREE and OPEN SOURCE components.

---

## 📋 Prerequisites

- **OS**: Windows, Linux, or macOS
- **RAM**: Minimum 16GB (32GB recommended for running Ollama with larger models)
- **Storage**: 100GB free space (for models and databases)
- **Optional**: NVIDIA GPU (for faster inference, but not required)

---

## 🚀 Step 1: Install Ollama (Local LLM Runtime)

### Windows
```powershell
# Download and install from official site
# Visit: https://ollama.com/download/windows
# Or use winget
winget install Ollama.Ollama
```

### Linux/macOS
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Pull Models
```bash
# Essential models for banking AI
ollama pull llama3.1:8b          # Primary model (4.7GB)
ollama pull nomic-embed-text     # Embeddings (274MB)
ollama pull mistral:7b           # Alternative LLM (4.1GB)

# Optional: If you have powerful GPU (>24GB VRAM)
ollama pull llama3.1:70b         # Powerful model (40GB)
```

### Verify Installation
```bash
ollama list
ollama run llama3.1:8b "Hello, I am a banking AI assistant"
```

---

## 🔑 Step 2: Get FREE API Keys

### NVIDIA NIM API (Free Embeddings & LLM)
1. Visit: https://build.nvidia.com/
2. Sign up (no credit card required)
3. Get API key from dashboard
4. Free tier includes:
   - 1000 embedding requests/day
   - Access to multiple models
   - No expiration

```bash
# Add to .env file
NVIDIA_API_KEY=nvapi-xxxxxx
```

### Groq API (Free Fast Inference)
1. Visit: https://console.groq.com/
2. Sign up with email
3. Generate API key
4. Free tier: 30 req/min, 14,400 req/day

```bash
# Add to .env
GROQ_API_KEY=gsk_xxxxxx
```

