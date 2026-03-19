"""Configuration Module - AI Agent Evaluation System

Loads application settings from environment variables using Pydantic BaseSettings.
All settings can be overridden via .env file.
"""

from typing import List
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application configuration settings"""
    
    # ========================================================================
    # Application Settings
    # ========================================================================
    app_name: str = "AI Agent Evaluation System"
    app_version: str = "1.0.0"
    debug: bool = False
    
    # ========================================================================
    # Server Configuration
    # ========================================================================
    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = True
    
    # ========================================================================
    # CORS Configuration
    # ========================================================================
    cors_origins: List[str] = ["*"]
    
    # ========================================================================
    # External API Keys and Configuration
    # ========================================================================
    # OpenAI - Required for LLM model generation
    openai_api_key: str = ""
    
    # LangSmith - Required for request tracing and monitoring
    langsmith_tracing: bool = True
    langsmith_endpoint: str = "https://api.smith.langchain.com"
    langsmith_api_key: str = ""
    langsmith_project: str = "evaluation_agent"
    langsmith_batch_size: int = 50
    langsmith_timeout_ms: int = 5000
    
    # ========================================================================
    # Database Configuration
    # ========================================================================
    # PostgreSQL - Stores evaluation results and system data
    database_url: str = "postgresql://postgres:pooja521689@localhost:5432/evaluation_agent"
    
    class Config:
        """Pydantic config for settings"""
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance (singleton pattern)
    
    Returns:
        Settings: Cached application settings
    """
    return Settings()


# ============================================================================
# Module-level Settings Instance
# ============================================================================
settings = get_settings()
