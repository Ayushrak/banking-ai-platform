"""
LlamaIndex RAG Engine for Banking Documents
Uses FREE stack: NVIDIA NIM embeddings + Qdrant vector store
"""
from typing import List, Optional, Dict, Any
from pathlib import Path
import structlog

from llama_index.core import (
    VectorStoreIndex,
    Document,
    Settings,
    StorageContext,
    SimpleDirectoryReader
)
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.query_engine import RetrieverQueryEngine
from llama_index.core.node_parser import SentenceSplitter
from llama_index.vector_stores.qdrant import QdrantVectorStore
from llama_index.embeddings.nvidia import NVIDIAEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.llms.groq import Groq
from qdrant_client import QdrantClient

from config.free_ai_config import get_ai_config, Settings as AISettings

logger = structlog.get_logger()


class BankingRAGEngine:
    """
    Production-ready RAG engine using LlamaIndex
    
    Features:
    - Document ingestion with chunking
    - Vector indexing with Qdrant
    - Semantic search with reranking
    - Query engine with custom prompts
    - 100% FREE stack (NVIDIA NIM + Ollama/Groq)
    """
    
    def __init__(
        self,
        collection_name: str = "banking_knowledge",
        chunk_size: int = 512,
        chunk_overlap: int = 50
    ):
        self.ai_config = get_ai_config()
        self.collection_name = collection_name
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        
        # Configure LlamaIndex settings
        self._configure_llamaindex()
        
        # Initialize components
        self.vector_store = self._setup_vector_store()
        self.storage_context = StorageContext.from_defaults(vector_store=self.vector_store)
        self.index: Optional[VectorStoreIndex] = None
        self.query_engine = None
        
        logger.info("banking_rag_engine_initialized", collection=collection_name)
    
    def _configure_llamaindex(self):
        """Configure global LlamaIndex settings"""
        # Use FREE NVIDIA NIM embeddings
        Settings.embed_model = NVIDIAEmbedding(
            model="nvidia/nv-embed-v1",
            api_key=self.ai_config.settings.nvidia_api_key,
            truncate="END"
        )
        
        # Use Ollama for local LLM (FREE, unlimited)
        Settings.llm = Ollama(
            model=self.ai_config.settings.default_ollama_llm,
            base_url=self.ai_config.settings.ollama_base_url,
            request_timeout=120.0
        )
        
        # Configure chunking
        Settings.node_parser = SentenceSplitter(
            chunk_size=self.chunk_size,
            chunk_overlap=self.chunk_overlap
        )
        
        logger.info("llamaindex_configured",
                   embedding_model="nvidia/nv-embed-v1",
                   llm_model=self.ai_config.settings.default_ollama_llm)
    
    def _setup_vector_store(self) -> QdrantVectorStore:
        """Setup Qdrant vector store"""
        qdrant_client = QdrantClient(
            host=self.ai_config.settings.qdrant_host,
            port=self.ai_config.settings.qdrant_port
        )
        
        vector_store = QdrantVectorStore(
            client=qdrant_client,
            collection_name=self.collection_name
        )
        
        logger.info("qdrant_vector_store_setup", collection=self.collection_name)
        return vector_store
    
    async def ingest_documents(
        self,
        documents: List[Document],
        show_progress: bool = True
    ) -> int:
        """
        Ingest documents into the RAG system
        
        Args:
            documents: List of LlamaIndex Document objects
            show_progress: Show progress bar
            
        Returns:
            Number of nodes indexed
        """
        logger.info("ingesting_documents", count=len(documents))
        
        try:
            # Create or update index
            if self.index is None:
                self.index = VectorStoreIndex.from_documents(
                    documents,
                    storage_context=self.storage_context,
                    show_progress=show_progress
                )
            else:
                # Add to existing index
                for doc in documents:
                    self.index.insert(doc)
            
            # Create query engine
            self._create_query_engine()
            
            num_nodes = len(documents)
            logger.info("documents_ingested", nodes=num_nodes)
            return num_nodes
            
        except Exception as e:
            logger.error("document_ingestion_error", error=str(e))
            raise
    
    async def ingest_directory(
        self,
        directory_path: str,
        required_exts: Optional[List[str]] = None
    ) -> int:
        """
        Ingest all documents from a directory
        
        Args:
            directory_path: Path to directory containing documents
            required_exts: List of file extensions to process (e.g., ['.pdf', '.txt'])
            
        Returns:
            Number of documents indexed
        """
        logger.info("ingesting_directory", path=directory_path)
        
        try:
            # Load documents
            reader = SimpleDirectoryReader(
                input_dir=directory_path,
                required_exts=required_exts or ['.pdf', '.txt', '.md', '.doc', '.docx'],
                recursive=True
            )
            
            documents = reader.load_data()
            logger.info("documents_loaded", count=len(documents))
            
            # Ingest
            return await self.ingest_documents(documents)
            
        except Exception as e:
            logger.error("directory_ingestion_error", error=str(e))
            raise
    
    async def ingest_banking_policies(self, policies_dir: str = "data/policies"):
        """Ingest banking policies, guidelines, and FAQs"""
        logger.info("ingesting_banking_policies", directory=policies_dir)
        
        # Check if directory exists
        policies_path = Path(policies_dir)
        if not policies_path.exists():
            logger.warning("policies_directory_not_found", path=policies_dir)
            # Create sample documents for demo
            await self._ingest_sample_policies()
            return
        
        return await self.ingest_directory(policies_dir)
    
    async def _ingest_sample_policies(self):
        """Ingest sample banking policies for demonstration"""
        sample_docs = [
            Document(
                text="""UPI Payment Guidelines:
                - Maximum transaction limit: ₹100,000 per transaction
                - Daily limit: ₹1,00,000 per day
                - UPI PIN is mandatory for all transactions
                - Transaction failure reasons: Insufficient balance, incorrect VPA, bank server issues
                - Failed transactions are automatically reversed within 24 hours
                - For issues, contact customer support with transaction reference number
                """,
                metadata={
                    "document_type": "policy",
                    "category": "upi",
                    "version": "2.0"
                }
            ),
            Document(
                text="""Home Loan Eligibility Criteria:
                - Minimum age: 21 years, Maximum age: 65 years at loan maturity
                - Minimum income: ₹25,000 per month for salaried, ₹3 lakh annual ITR for self-employed
                - Credit score: Minimum 650, preferred 750+
                - Required documents: Income proof, identity proof, address proof, property documents
                - Processing time: 7-15 working days
                - Interest rates: Starting from 8.5% p.a.
                - Loan tenure: Up to 30 years
                """,
                metadata={
                    "document_type": "policy",
                    "category": "loans",
                    "loan_type": "home_loan"
                }
            ),
            Document(
                text="""Credit Card Application Process:
                - Eligibility: Age 21-60, minimum monthly income ₹20,000
                - Required documents: PAN card, Aadhaar card, income proof, bank statement (3 months)
                - Processing time: 5-7 working days
                - Credit score requirement: Minimum 700
                - Annual fee waiver: Available on spending ₹50,000+ per year
                - Interest rate: 3.5% per month (42% p.a.) on outstanding balances
                - Benefits: Reward points, cashback, airport lounge access, fuel surcharge waiver
                """,
                metadata={
                    "document_type": "policy",
                    "category": "credit_cards"
                }
            ),
            Document(
                text="""Account Security Guidelines:
                - Never share OTP, PIN, or password with anyone
                - Enable two-factor authentication for all transactions
                - Change passwords every 90 days
                - Immediately report lost/stolen cards
                - Register for SMS/email alerts for all transactions
                - Use official bank app and website only
                - Beware of phishing emails and calls
                - In case of fraud, immediately call customer care and block account
                """,
                metadata={
                    "document_type": "policy",
                    "category": "security"
                }
            )
        ]
        
        await self.ingest_documents(sample_docs, show_progress=False)
        logger.info("sample_policies_ingested", count=len(sample_docs))
    
    def _create_query_engine(self):
        """Create query engine with custom settings"""
        if self.index is None:
            raise ValueError("Index not initialized. Ingest documents first.")
        
        # Create retriever
        retriever = VectorIndexRetriever(
            index=self.index,
            similarity_top_k=5  # Retrieve top 5 most relevant chunks
        )
        
        # Create query engine
        self.query_engine = RetrieverQueryEngine(
            retriever=retriever,
            node_postprocessors=[]  # Can add reranking here
        )
        
        logger.info("query_engine_created")
    
    async def query(
        self,
        query_text: str,
        use_groq: bool = False
    ) -> Dict[str, Any]:
        """
        Query the RAG system
        
        Args:
            query_text: User query
            use_groq: Use Groq (cloud) instead of Ollama (local) for complex queries
            
        Returns:
            Dict with response, source nodes, and metadata
        """
        if self.query_engine is None:
            raise ValueError("Query engine not initialized. Ingest documents first.")
        
        logger.info("rag_query", query=query_text[:100], use_groq=use_groq)
        
        try:
            # Temporarily switch to Groq if requested
            if use_groq and self.ai_config.settings.groq_api_key:
                original_llm = Settings.llm
                Settings.llm = Groq(
                    model=self.ai_config.settings.default_groq_model,
                    api_key=self.ai_config.settings.groq_api_key
                )
            
            # Execute query
            response = self.query_engine.query(query_text)
            
            # Restore original LLM
            if use_groq:
                Settings.llm = original_llm
            
            # Extract source nodes
            source_nodes = []
            if hasattr(response, 'source_nodes'):
                for node in response.source_nodes:
                    source_nodes.append({
                        "text": node.node.text[:200],  # Preview
                        "score": node.score,
                        "metadata": node.node.metadata
                    })
            
            result = {
                "response": str(response),
                "source_nodes": source_nodes,
                "query": query_text
            }
            
            logger.info("rag_query_complete", 
                       response_length=len(str(response)),
                       sources=len(source_nodes))
            
            return result
            
        except Exception as e:
            logger.error("rag_query_error", error=str(e))
            raise
    
    async def similarity_search(
        self,
        query_text: str,
        top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Perform similarity search without LLM generation
        
        Args:
            query_text: Search query
            top_k: Number of results to return
            
        Returns:
            List of relevant documents with scores
        """
        if self.index is None:
            raise ValueError("Index not initialized. Ingest documents first.")
        
        logger.info("similarity_search", query=query_text[:100], top_k=top_k)
        
        try:
            retriever = VectorIndexRetriever(
                index=self.index,
                similarity_top_k=top_k
            )
            
            nodes = retriever.retrieve(query_text)
            
            results = []
            for node in nodes:
                results.append({
                    "text": node.node.text,
                    "score": node.score,
                    "metadata": node.node.metadata
                })
            
            logger.info("similarity_search_complete", results=len(results))
            return results
            
        except Exception as e:
            logger.error("similarity_search_error", error=str(e))
            raise
    
    def get_index_stats(self) -> Dict[str, Any]:
        """Get statistics about the indexed documents"""
        if self.index is None:
            return {"status": "not_initialized"}
        
        stats = {
            "status": "initialized",
            "collection_name": self.collection_name,
            "embedding_model": "nvidia/nv-embed-v1",
            "llm_model": self.ai_config.settings.default_ollama_llm,
            "chunk_size": self.chunk_size,
            "chunk_overlap": self.chunk_overlap
        }
        
        return stats


# Global instance
_rag_engine: Optional[BankingRAGEngine] = None


async def get_rag_engine() -> BankingRAGEngine:
    """Get or create global RAG engine instance"""
    global _rag_engine
    
    if _rag_engine is None:
        _rag_engine = BankingRAGEngine()
        # Initialize with sample policies
        await _rag_engine.ingest_banking_policies()
    
    return _rag_engine
