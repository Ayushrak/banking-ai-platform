"""
100% FREE AI Stack Configuration
Uses: NVIDIA NIM (free), Groq (free), Ollama (local), Qdrant (open source), Neo4j Community (free)
"""
import os
from typing import Optional
from enum import Enum

from pydantic_settings import BaseSettings
from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings, ChatNVIDIA
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.chat_models import ChatOllama
from langchain_groq import ChatGroq
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer


class EmbeddingProvider(str, Enum):
    NVIDIA = "nvidia"  # FREE API
    OLLAMA = "ollama"  # Local FREE
    SENTENCE_TRANSFORMERS = "sentence_transformers"  # Local FREE


class LLMProvider(str, Enum):
    OLLAMA = "ollama"  # Local FREE, unlimited
    GROQ = "groq"  # Cloud FREE, 14,400 req/day
    NVIDIA = "nvidia"  # Cloud FREE tier


class Settings(BaseSettings):
    # FREE API Keys (optional but recommended)
    nvidia_api_key: Optional[str] = None
    groq_api_key: Optional[str] = None
    
    # Local Services
    ollama_base_url: str = "http://localhost:11434"
    
    # Vector Store (Qdrant - FREE open source)
    qdrant_host: str = "localhost"
    qdrant_port: int = 6333
    
    # Graph Database (Neo4j Community - FREE)
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "banking123"
    
    # Default Models
    default_ollama_llm: str = "llama3.1:8b"
    default_ollama_embedding: str = "nomic-embed-text"
    default_groq_model: str = "llama-3.1-70b-versatile"
    default_nvidia_embedding: str = "nvidia/nv-embed-v1"
    default_sentence_transformer: str = "all-mpnet-base-v2"
    
    # Strategy
    prefer_local: bool = True  # Prefer local models for privacy
    
    class Config:
        env_file = ".env"
        case_sensitive = False


class FreeAIConfig:
    """
    Configuration for 100% FREE AI stack
    
    Features:
    - Automatic fallback if API fails
    - Prefer local for privacy
    - Use cloud for complex queries
    - Zero monthly cost
    """
    
    def __init__(self, settings: Optional[Settings] = None):
        self.settings = settings or Settings()
        self._qdrant_client = None
        self._neo4j_driver = None
        self._sentence_transformer = None
    
    # ============================================
    # EMBEDDINGS (100% FREE)
    # ============================================
    
    def get_embeddings(
        self,
        provider: EmbeddingProvider = EmbeddingProvider.NVIDIA,
        fallback_to_local: bool = True
    ):
        """
        Get embeddings with automatic fallback
        
        Priority:
        1. NVIDIA NIM API (free, high quality)
        2. Ollama (local, unlimited)
        3. Sentence Transformers (local, fastest)
        """
        if provider == EmbeddingProvider.NVIDIA and self.settings.nvidia_api_key:
            try:
                return NVIDIAEmbeddings(
                    model=self.settings.default_nvidia_embedding,
                    api_key=self.settings.nvidia_api_key
                )
            except Exception as e:
                print(f"⚠️  NVIDIA embeddings failed: {e}")
                if not fallback_to_local:
                    raise
                print("✅ Falling back to local Ollama embeddings")
                provider = EmbeddingProvider.OLLAMA
        
        if provider == EmbeddingProvider.OLLAMA:
            return OllamaEmbeddings(
                model=self.settings.default_ollama_embedding,
                base_url=self.settings.ollama_base_url
            )
        
        if provider == EmbeddingProvider.SENTENCE_TRANSFORMERS:
            if self._sentence_transformer is None:
                self._sentence_transformer = SentenceTransformer(
                    self.settings.default_sentence_transformer
                )
            # Wrap in LangChain-compatible interface
            return SentenceTransformerEmbeddings(self._sentence_transformer)
    
    # ============================================
    # LLM (100% FREE)
    # ============================================
    
    def get_llm(
        self,
        provider: LLMProvider = LLMProvider.OLLAMA,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None
    ):
        """
        Get LLM with smart provider selection
        
        Recommendations:
        - Simple queries: Ollama (local, private, unlimited)
        - Complex queries: Groq (cloud, fast, 14,400/day free)
        - Testing: NVIDIA NIM (cloud, free tier)
        """
        if provider == LLMProvider.OLLAMA:
            return ChatOllama(
                model=self.settings.default_ollama_llm,
                base_url=self.settings.ollama_base_url,
                temperature=temperature
            )
        
        if provider == LLMProvider.GROQ and self.settings.groq_api_key:
            return ChatGroq(
                model=self.settings.default_groq_model,
                api_key=self.settings.groq_api_key,
                temperature=temperature,
                max_tokens=max_tokens
            )
        
        if provider == LLMProvider.NVIDIA and self.settings.nvidia_api_key:
            return ChatNVIDIA(
                model="meta/llama-3.1-70b-instruct",
                api_key=self.settings.nvidia_api_key,
                temperature=temperature
            )
        
        # Fallback to local Ollama
        print("⚠️  Requested provider not available, falling back to Ollama")
        return ChatOllama(
            model=self.settings.default_ollama_llm,
            base_url=self.settings.ollama_base_url,
            temperature=temperature
        )
    
    def get_smart_llm(self, complexity: str = "simple"):
        """
        Automatically select best FREE LLM based on complexity
        
        Args:
            complexity: "simple" | "medium" | "complex"
        """
        if complexity == "simple" or self.settings.prefer_local:
            # Use local for privacy and unlimited queries
            return self.get_llm(LLMProvider.OLLAMA)
        
        if complexity == "complex" and self.settings.groq_api_key:
            # Use Groq for fast, powerful inference
            return self.get_llm(LLMProvider.GROQ)
        
        # Default to local
        return self.get_llm(LLMProvider.OLLAMA)
    
    # ============================================
    # VECTOR STORE (FREE - Qdrant)
    # ============================================
    
    @property
    def qdrant_client(self) -> QdrantClient:
        """Get Qdrant client (open source, self-hosted, FREE)"""
        if self._qdrant_client is None:
            self._qdrant_client = QdrantClient(
                host=self.settings.qdrant_host,
                port=self.settings.qdrant_port
            )
        return self._qdrant_client
    
    def get_vector_store(
        self,
        collection_name: str,
        embedding_provider: EmbeddingProvider = EmbeddingProvider.NVIDIA
    ) -> QdrantVectorStore:
        """
        Get Qdrant vector store with embeddings
        
        Args:
            collection_name: Name of the collection
            embedding_provider: Which FREE embedding to use
        """
        embeddings = self.get_embeddings(provider=embedding_provider)
        
        return QdrantVectorStore(
            client=self.qdrant_client,
            collection_name=collection_name,
            embedding=embeddings
        )
    
    # ============================================
    # GRAPH DATABASE (FREE - Neo4j Community)
    # ============================================
    
    @property
    def neo4j_driver(self):
        """Get Neo4j driver (community edition, FREE)"""
        if self._neo4j_driver is None:
            self._neo4j_driver = GraphDatabase.driver(
                self.settings.neo4j_uri,
                auth=(self.settings.neo4j_user, self.settings.neo4j_password)
            )
        return self._neo4j_driver
    
    def get_graph_session(self):
        """Get Neo4j session for graph queries"""
        return self.neo4j_driver.session()
    
    def close(self):
        """Close all connections"""
        if self._neo4j_driver:
            self._neo4j_driver.close()
        if self._qdrant_client:
            self._qdrant_client.close()


class SentenceTransformerEmbeddings:
    """Wrapper to make Sentence Transformers compatible with LangChain"""
    
    def __init__(self, model: SentenceTransformer):
        self.model = model
    
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        embeddings = self.model.encode(texts)
        return embeddings.tolist()
    
    def embed_query(self, text: str) -> list[float]:
        embedding = self.model.encode([text])[0]
        return embedding.tolist()


# Singleton instance
_config_instance: Optional[FreeAIConfig] = None


def get_ai_config() -> FreeAIConfig:
    """Get global AI configuration instance"""
    global _config_instance
    if _config_instance is None:
        _config_instance = FreeAIConfig()
    return _config_instance
