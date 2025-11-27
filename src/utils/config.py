"""Configuration management using Pydantic settings."""

from typing import Literal
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # LLM Configuration
    openai_api_key: str = Field(..., description="OpenAI API key")
    anthropic_api_key: str = Field("", description="Anthropic API key (optional)")
    model_name: str = Field("gpt-4", description="LLM model to use")
    temperature: float = Field(0.0, ge=0.0, le=1.0, description="LLM temperature")
    max_tokens: int = Field(8000, gt=0, description="Maximum tokens per request")
    max_retries: int = Field(3, gt=0, description="Maximum retry attempts")
    
    # Vector Database
    chroma_host: str = Field("chromadb", description="ChromaDB host")
    chroma_port: int = Field(8000, description="ChromaDB port")
    
    # Application Settings
    environment: Literal["development", "production"] = Field("development")
    debug: bool = Field(False, description="Enable debug mode")
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"] = Field("INFO")
    
    # Agent Settings
    enable_knowledge_base: bool = Field(True, description="Enable RAG from knowledge base")
    kb_top_k: int = Field(5, gt=0, description="Number of KB chunks to retrieve")
    validation_level: Literal["low", "medium", "high"] = Field("medium")
    
    class Config:
        """Pydantic configuration."""
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()

