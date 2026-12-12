"""Lazy 100% FREE AI Stack Configuration
Only imports what's needed, when it's needed. No heavy dependencies at module level.
"""

import os
from typing import Optional
from enum import Enum


class EmbeddingProvider(str, Enum):
    NVIDIA = "nvidia"  # FREE API
    OLLAMA = "ollama"  # Local FREE
    SENTENCE_TRANSFORMERS = "sentence_transformers"  # Local FREE


class LLMProvider(str, Enum):
    OLLAMA = "ollama"  # Local FREE, unlimited
    GROQ = "groq"  # Cloud FREE, 14,400 req/day
    NVIDIA = "nvidia"  # Cloud FREE tier


# Lightweight settings - no heavy framework imports at module level
try:
    from pydantic_settings import BaseSettings

    class Settings(BaseSettings):
        """Minimal settings - only config values, no framework imports at top level."""

        nvidia_api_key: Optional[str] = None
        groq_api_key: Optional[str] = None
        ollama_base_url: str = "http://localhost:11434"
        qdrant_host: str = "localhost"
        qdrant_port: int = 6333
        neo4j_uri: str = "bolt://localhost:7687"
        neo4j_user: str = "neo4j"
        neo4j_password: str = "banking123"
        default_ollama_llm: str = "llama3.1:8b"
        default_ollama_embedding: str = "nomic-embed-text"
        default_groq_model: str = "llama-3.1-70b-versatile"
        default_nvidia_embedding: str = "nvidia/nv-embed-v1"
        default_sentence_transformer: str = "all-mpnet-base-v2"
        prefer_local: bool = True

        class Config:
            env_file = ".env"
            case_sensitive = False

except ImportError:
    # Fallback if pydantic_settings not available
    class Settings:
        nvidia_api_key = None
        groq_api_key = None
        ollama_base_url = "http://localhost:11434"
        qdrant_host = "localhost"
        qdrant_port = 6333
        neo4j_uri = "bolt://localhost:7687"
        neo4j_user = "neo4j"
        neo4j_password = "banking123"
        default_ollama_llm = "llama3.1:8b"
        default_ollama_embedding = "nomic-embed-text"
        default_groq_model = "llama-3.1-70b-versatile"
        default_nvidia_embedding = "nvidia/nv-embed-v1"
        default_sentence_transformer = "all-mpnet-base-v2"
        prefer_local = True


class FreeAIConfig:
    """Lazy configuration for 100% FREE AI stack - heavy imports happen only when needed."""

    def __init__(self, settings=None):
        self.settings = settings or Settings()

    # ============================================
    # EMBEDDINGS (imported lazily)
    # ============================================

    def get_embeddings(
        self,
        provider: EmbeddingProvider = EmbeddingProvider.NVIDIA,
        fallback_to_local: bool = True,
    ):
        """Get embeddings with automatic fallback - imports happen only when called."""

        if provider == EmbeddingProvider.NVIDIA and self.settings.nvidia_api_key:
            try:
                # Lazy import - only when NVIDIA requested
                from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings

                return NVIDIAEmbeddings(
                    model=self.settings.default_nvidia_embedding,
                    api_key=self.settings.nvidia_api_key,
                )
            except Exception as e:
                print(f"⚠️  NVIDIA embeddings failed: {e}")
                if not fallback_to_local:
                    raise
                print("✅ Falling back to local Ollama embeddings")
                provider = EmbeddingProvider.OLLAMA

        if provider == EmbeddingProvider.OLLAMA:
            # Lazy import - only when Ollama requested
            from langchain_community.embeddings import OllamaEmbeddings

            return OllamaEmbeddings(
                model=self.settings.default_ollama_embedding,
                base_url=self.settings.ollama_base_url,
            )

        if provider == EmbeddingProvider.SENTENCE_TRANSFORMERS:
            # Lazy import - only when sentence-transformers requested
            from sentence_transformers import SentenceTransformer

            if getattr(self, "_sentence_transformer", None) is None:
                self._sentence_transformer = SentenceTransformer(
                    self.settings.default_sentence_transformer
                )
            # Wrap in LangChain-compatible interface
            from langchain.embeddings import HuggingFaceEmbeddings

            return HuggingFaceEmbeddings(
                model_name=self.settings.default_sentence_transformer,
            )

    # ============================================
    # LLM (imported lazily)
    # ============================================

    def get_llm(
        self,
        provider: LLMProvider = LLMProvider.OLLAMA,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
    ):
        """Get LLM with smart provider selection - imports happen only when called."""

        if provider == LLMProvider.OLLAMA:
            # Lazy import - only when Ollama requested
            from langchain_community.chat_models import ChatOllama

            return ChatOllama(
                model=self.settings.default_ollama_llm,
                base_url=self.settings.ollama_base_url,
                temperature=temperature,
            )

        if provider == LLMProvider.GROQ and self.settings.groq_api_key:
            # Lazy import - only when Groq requested
            from langchain_groq import ChatGroq

            return ChatGroq(
                model=self.settings.default_groq_model,
                api_key=self.settings.groq_api_key,
                temperature=temperature,
                max_tokens=max_tokens,
            )

        if provider == LLMProvider.NVIDIA and self.settings.nvidia_api_key:
            # Lazy import - only when NVIDIA requested
            from langchain_nvidia_ai_endpoints import ChatNVIDIA

            return ChatNVIDIA(
                model="meta/llama-3.1-70b-instruct",
                api_key=self.settings.nvidia_api_key,
                temperature=temperature,
            )

        # Fallback to local Ollama
        print("⚠️  Requested provider not available, falling back to Ollama")
        from langchain_community.chat_models import ChatOllama

        return ChatOllama(
            model=self.settings.default_ollama_llm,
            base_url=self.settings.ollama_base_url,
            temperature=temperature,
        )

    def get_smart_llm(self, complexity: str = "simple"):
        """Automatically select best FREE LLM based on complexity - lazy imports."""
        if complexity == "simple" or self.settings.prefer_local:
            return self.get_llm(LLMProvider.OLLAMA)

        if complexity == "complex" and self.settings.groq_api_key:
            return self.get_llm(LLMProvider.GROQ)

        return self.get_llm(LLMProvider.OLLAMA)

    # ============================================
    # VECTOR STORE (imported lazily)
    # ============================================

    @property
    def qdrant_client(self) -> "QdrantClient":
        """Get Qdrant client - imported lazily."""
        from qdrant_client import QdrantClient

        if self._qdrant_client is None:
            self._qdrant_client = QdrantClient(
                host=self.settings.qdrant_host,
                port=self.settings.qdrant_port,
            )
        return self._qdrant_client

    def get_vector_store(
        self,
        collection_name: str,
        embedding_provider: EmbeddingProvider = EmbeddingProvider.NVIDIA,
    ) -> "QdrantVectorStore":
        """Get Qdrant vector store with lazy embeddings."""
        from langchain_qdrant import QdrantVectorStore

        embeddings = self.get_embeddings(provider=embedding_provider)
        return QdrantVectorStore(
            client=self.qdrant_client,
            collection_name=collection_name,
            embedding=embeddings,
        )

    # ============================================
    # GRAPH DATABASE (imported lazily)
    # ============================================

    @property
    def neo4j_driver(self):
        """Get Neo4j driver - imported lazily."""
        from neo4j import GraphDriver

        if self._neo4j_driver is None:
            self._neo4j_driver = GraphDriver.driver(
                self.settings.neo4j_uri, auth=(self.settings.neo4j_user, self.settings.neo4j_password)
            )
        return self._neo4j_driver

    def get_graph_session(self):
        """Get Neo4j session for graph queries."""
        return self.neo4j_driver.session()

    def close(self):
        """Close all connections."""
        if hasattr(self, "_neo4j_driver") and self._neo4j_driver:
            try:
                self._neo4j_driver.close()
            except Exception:
                pass
        if hasattr(self, "_qdrant_client") and self._qdrant_client:
            try:
                self._qdrant_client.close()
            except Exception:
                pass


# Singleton instance
_config_instance: Optional[FreeAIConfig] = None


def get_ai_config() -> FreeAIConfig:
    """Get global AI configuration instance."""
    global _config_instance
    if _config_instance is None:
        _config_instance = FreeAIConfig()
    return _config_instance