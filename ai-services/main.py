"""
Banking AI Platform - AI Orchestration Service
100% FREE Stack: Ollama + NVIDIA NIM + Groq + Qdrant + Neo4j Community
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import structlog

from config.free_ai_config import get_ai_config, LLMProvider, EmbeddingProvider

# Initialize logger
logger = structlog.get_logger()

# Initialize FastAPI app
app = FastAPI(
    title="Banking AI Orchestration Service",
    description="100% FREE AI stack for banking operations",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure properly in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Get AI configuration
ai_config = get_ai_config()


# ============================================
# REQUEST/RESPONSE MODELS
# ============================================

class ChatRequest(BaseModel):
    message: str
    user_id: str
    session_id: Optional[str] = None
    use_cloud: bool = False  # True for complex queries


class ChatResponse(BaseModel):
    response: str
    session_id: str
    provider: str
    tokens_used: Optional[int] = None


class DocumentRequest(BaseModel):
    document_id: str
    document_type: str
    user_id: str


class DocumentResponse(BaseModel):
    document_id: str
    extracted_data: dict
    classification: str
    confidence: float


class BankComparisonRequest(BaseModel):
    product_type: str  # "loan", "credit_card", "deposit"
    user_profile: dict
    amount: Optional[float] = None


class BankComparisonResponse(BaseModel):
    comparisons: List[dict]
    recommendation: str
    reasoning: str


# ============================================
# HEALTH CHECK
# ============================================

@app.get("/health")
async def health_check():
    """Check if all FREE services are available"""
    health_status = {
        "status": "healthy",
        "services": {}
    }
    
    # Check Qdrant
    try:
        collections = ai_config.qdrant_client.get_collections()
        health_status["services"]["qdrant"] = "healthy"
    except Exception as e:
        health_status["services"]["qdrant"] = f"unhealthy: {str(e)}"
        health_status["status"] = "degraded"
    
    # Check Neo4j
    try:
        with ai_config.get_graph_session() as session:
            session.run("RETURN 1")
        health_status["services"]["neo4j"] = "healthy"
    except Exception as e:
        health_status["services"]["neo4j"] = f"unhealthy: {str(e)}"
        health_status["status"] = "degraded"
    
    # Check Ollama
    try:
        llm = ai_config.get_llm(LLMProvider.OLLAMA)
        health_status["services"]["ollama"] = "healthy"
    except Exception as e:
        health_status["services"]["ollama"] = f"unhealthy: {str(e)}"
        health_status["status"] = "degraded"
    
    return health_status


@app.get("/")
async def root():
    return {
        "service": "Banking AI Orchestration",
        "version": "1.0.0",
        "stack": {
            "llm": ["Ollama (FREE)", "Groq (FREE)", "NVIDIA NIM (FREE)"],
            "embeddings": ["NVIDIA NIM (FREE)", "Ollama (FREE)", "Sentence Transformers (FREE)"],
            "vector_store": "Qdrant (Open Source)",
            "graph_db": "Neo4j Community (FREE)",
            "cost": "$0/month"
        },
        "docs": "/docs"
    }


# ============================================
# CUSTOMER SERVICE CHAT
# ============================================

@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    AI-powered customer service chat with LangGraph workflow
    
    Uses:
    - LangGraph for multi-step reasoning
    - Ollama (local) for simple queries (privacy + unlimited)
    - Groq (cloud) for complex queries (speed + power)
    - RAG with Qdrant for context retrieval
    """
    try:
        logger.info("chat_request", user_id=request.user_id, message_length=len(request.message))
        
        # Import workflow
        from agents.workflows.customer_service import create_customer_service_workflow
        
        # Create and run workflow
        workflow = create_customer_service_workflow()
        result = await workflow.handle_query(
            user_id=request.user_id,
            session_id=request.session_id or f"session-{request.user_id}",
            query=request.message,
            conversation_history=[]  # TODO: Load from Redis/session store
        )
        
        # Determine provider used
        provider = "Groq" if result.get("intent") in ["COMPLAINT", "LOAN_QUERY"] else "Ollama"
        
        logger.info("chat_response", 
                   provider=provider, 
                   intent=result["intent"],
                   sentiment=result["sentiment"],
                   escalated=result["needs_escalation"])
        
        # Add escalation message if needed
        response_text = result["response"]
        if result["needs_escalation"]:
            response_text += "\n\n[This conversation has been escalated to a human agent who will contact you shortly.]"
        
        return ChatResponse(
            response=response_text,
            session_id=result["session_id"],
            provider=provider
        )
        
    except Exception as e:
        logger.error("chat_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Chat failed: {str(e)}")


# ============================================
# DOCUMENT PROCESSING
# ============================================

@app.post("/api/v1/documents/analyze", response_model=DocumentResponse)
async def analyze_document(request: DocumentRequest):
    """
    Analyze and extract information from banking documents
    
    Uses:
    - LangGraph workflow for document processing
    - LlamaIndex for document processing
    - NVIDIA NIM embeddings (FREE)
    - Qdrant for vector storage
    """
    try:
        logger.info("document_analysis", document_id=request.document_id, type=request.document_type)
        
        # Import workflow
        from agents.workflows.document_processing import create_document_workflow
        
        # Create and run workflow
        workflow = create_document_workflow()
        result = await workflow.process_document(
            document_id=request.document_id,
            document_type=request.document_type
        )
        
        return DocumentResponse(
            document_id=result["document_id"],
            extracted_data=result.get("extracted_data", {}),
            classification=result.get("classification", "UNKNOWN"),
            confidence=result.get("classification_confidence", 0.0)
        )
        
    except Exception as e:
        logger.error("document_analysis_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Document analysis failed: {str(e)}")


# ============================================
# BANK COMPARISON
# ============================================

@app.post("/api/v1/compare/banks", response_model=BankComparisonResponse)
async def compare_banks(request: BankComparisonRequest):
    """
    Compare banking products across multiple banks
    
    Uses:
    - Web scraping for current rates
    - RAG with Qdrant for product information
    - CrewAI for multi-agent analysis
    """
    try:
        logger.info("bank_comparison", product_type=request.product_type)
        
        # TODO: Implement bank comparison workflow
        # 1. Scrape current rates from bank websites
        # 2. Retrieve stored product information from Qdrant
        # 3. Use CrewAI agents to analyze and compare
        # 4. Generate personalized recommendation
        
        # Placeholder response
        return BankComparisonResponse(
            comparisons=[
                {
                    "bank": "HDFC Bank",
                    "rate": 8.5,
                    "features": ["Low interest", "Quick approval"],
                    "score": 8.5
                },
                {
                    "bank": "ICICI Bank",
                    "rate": 8.75,
                    "features": ["Flexible tenure", "Online application"],
                    "score": 8.0
                }
            ],
            recommendation="HDFC Bank",
            reasoning="Lower interest rate and faster approval process"
        )
        
    except Exception as e:
        logger.error("bank_comparison_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Bank comparison failed: {str(e)}")


# ============================================
# VECTOR SEARCH
# ============================================

@app.get("/api/v1/search")
async def semantic_search(query: str, collection: str = "banking_docs", limit: int = 5):
    """
    Semantic search across banking documents using LlamaIndex RAG
    
    Uses:
    - NVIDIA NIM embeddings (FREE)
    - Qdrant vector search
    - LlamaIndex query engine
    """
    try:
        logger.info("semantic_search", query=query, collection=collection)
        
        # Get RAG engine
        from agents.rag.llamaindex_engine import get_rag_engine
        rag_engine = await get_rag_engine()
        
        # Perform similarity search
        results = await rag_engine.similarity_search(query, top_k=limit)
        
        return {
            "query": query,
            "results": results,
            "engine": "llamaindex",
            "embedding_model": "nvidia/nv-embed-v1"
        }
        
    except Exception as e:
        logger.error("search_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")


# ============================================
# GRAPH QUERIES
# ============================================

@app.get("/api/v1/graph/customer/{customer_id}")
async def get_customer_graph(customer_id: str):
    """
    Get customer relationship graph
    
    Uses:
    - Neo4j Community Edition (FREE)
    """
    try:
        logger.info("customer_graph", customer_id=customer_id)
        
        with ai_config.get_graph_session() as session:
            result = session.run("""
                MATCH (c:Customer {id: $customer_id})-[r]->(n)
                RETURN c, type(r) as relationship, n
                LIMIT 20
            """, customer_id=customer_id)
            
            relationships = []
            for record in result:
                relationships.append({
                    "customer": dict(record["c"]),
                    "relationship": record["relationship"],
                    "connected_entity": dict(record["n"])
                })
            
            return {
                "customer_id": customer_id,
                "relationships": relationships
            }
        
    except Exception as e:
        logger.error("graph_query_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Graph query failed: {str(e)}")


# ============================================
# LIFECYCLE EVENTS
# ============================================

@app.on_event("startup")
async def startup_event():
    logger.info("startup", message="Banking AI Orchestration Service starting...")
    logger.info("stack_info", message="Using 100% FREE stack", cost="$0/month")


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("shutdown", message="Closing connections...")
    ai_config.close()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
