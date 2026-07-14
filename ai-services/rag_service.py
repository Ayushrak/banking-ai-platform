"""
Standalone RAG Service API
Can be run independently or imported by main FastAPI app
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import structlog
import uvicorn

from agents.rag.llamaindex_engine import get_rag_engine

logger = structlog.get_logger()

# Create FastAPI app
app = FastAPI(
    title="Banking RAG Service",
    description="LlamaIndex-powered RAG for banking documents (100% FREE stack)",
    version="1.0.0"
)


# ============================================
# REQUEST/RESPONSE MODELS
# ============================================

class RAGQueryRequest(BaseModel):
    query: str
    use_groq: bool = False
    top_k: int = 5


class RAGQueryResponse(BaseModel):
    query: str
    response: str
    sources: List[Dict[str, Any]]
    engine: str
    model_used: str


class SimilaritySearchRequest(BaseModel):
    query: str
    top_k: int = 5


class IngestRequest(BaseModel):
    texts: List[str]
    metadatas: Optional[List[Dict[str, Any]]] = None


# ============================================
# RAG ENDPOINTS
# ============================================

@app.get("/")
async def root():
    return {
        "service": "Banking RAG Service",
        "engine": "LlamaIndex",
        "stack": {
            "embeddings": "NVIDIA NIM (FREE)",
            "vector_store": "Qdrant (Open Source)",
            "llm_local": "Ollama (FREE)",
            "llm_cloud": "Groq (FREE tier)"
        },
        "cost": "$0/month",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check for RAG service"""
    try:
        rag_engine = await get_rag_engine()
        stats = rag_engine.get_index_stats()
        return {
            "status": "healthy",
            "rag_engine": stats
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "error": str(e)
        }


@app.post("/query", response_model=RAGQueryResponse)
async def query_rag(request: RAGQueryRequest):
    """
    Query banking knowledge base with RAG
    
    Uses LlamaIndex for:
    - Semantic search across banking documents
    - Context-aware response generation
    - Source attribution
    """
    try:
        logger.info("rag_query_request", query=request.query[:100])
        
        # Get RAG engine
        rag_engine = await get_rag_engine()
        
        # Query
        result = await rag_engine.query(
            query_text=request.query,
            use_groq=request.use_groq
        )
        
        # Determine model used
        if request.use_groq:
            model_used = rag_engine.ai_config.settings.default_groq_model
        else:
            model_used = rag_engine.ai_config.settings.default_ollama_llm
        
        response = RAGQueryResponse(
            query=result["query"],
            response=result["response"],
            sources=result["source_nodes"],
            engine="llamaindex",
            model_used=model_used
        )
        
        logger.info("rag_query_complete", 
                   response_length=len(response.response),
                   sources=len(response.sources))
        
        return response
        
    except Exception as e:
        logger.error("rag_query_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Query failed: {str(e)}")


@app.post("/search")
async def similarity_search(request: SimilaritySearchRequest):
    """
    Semantic similarity search without LLM generation
    
    Returns most relevant document chunks
    """
    try:
        logger.info("similarity_search_request", query=request.query[:100])
        
        # Get RAG engine
        rag_engine = await get_rag_engine()
        
        # Search
        results = await rag_engine.similarity_search(
            query_text=request.query,
            top_k=request.top_k
        )
        
        return {
            "query": request.query,
            "results": results,
            "count": len(results),
            "engine": "llamaindex",
            "embedding_model": "nvidia/nv-embed-v1"
        }
        
    except Exception as e:
        logger.error("similarity_search_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


@app.post("/ingest")
async def ingest_documents(request: IngestRequest):
    """
    Ingest new documents into RAG system
    
    Accepts list of texts with optional metadata
    """
    try:
        logger.info("ingest_request", count=len(request.texts))
        
        # Get RAG engine
        rag_engine = await get_rag_engine()
        
        # Create documents
        from llama_index.core import Document
        
        documents = []
        for i, text in enumerate(request.texts):
            metadata = request.metadatas[i] if request.metadatas and i < len(request.metadatas) else {}
            documents.append(Document(text=text, metadata=metadata))
        
        # Ingest
        num_nodes = await rag_engine.ingest_documents(documents, show_progress=False)
        
        return {
            "status": "success",
            "documents_ingested": len(documents),
            "nodes_created": num_nodes
        }
        
    except Exception as e:
        logger.error("ingest_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Ingestion failed: {str(e)}")


@app.get("/stats")
async def get_stats():
    """Get RAG engine statistics"""
    try:
        rag_engine = await get_rag_engine()
        return rag_engine.get_index_stats()
    except Exception as e:
        logger.error("stats_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Failed to get stats: {str(e)}")


# ============================================
# STARTUP/SHUTDOWN
# ============================================

@app.on_event("startup")
async def startup_event():
    logger.info("rag_service_starting")
    # Initialize RAG engine with sample data
    try:
        rag_engine = await get_rag_engine()
        logger.info("rag_engine_initialized", stats=rag_engine.get_index_stats())
    except Exception as e:
        logger.error("rag_initialization_error", error=str(e))


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("rag_service_shutting_down")


# ============================================
# RUN STANDALONE
# ============================================

if __name__ == "__main__":
    uvicorn.run(
        "rag_service:app",
        host="0.0.0.0",
        port=8001,
        reload=True,
        log_level="info"
    )
