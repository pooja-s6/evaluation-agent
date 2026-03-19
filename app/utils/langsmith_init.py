"""
LangSmith Integration Module
Initializes LangSmith tracing for the AI Agent Evaluation System
"""
import os
from app.config import settings


def init_langsmith():
    """
    Initialize LangSmith tracing based on environment variables
    
    This function sets up environment variables for LangSmith client library.
    LangSmith will automatically use these when LANGSMITH_TRACING is enabled.
    """
    
    if not settings.langsmith_tracing:
        print("[LangSmith] Tracing is disabled")
        return
    
    # Set environment variables for LangSmith SDK
    # The LangSmith client will pick these up automatically
    os.environ["LANGSMITH_TRACING"] = str(settings.langsmith_tracing).lower()
    os.environ["LANGSMITH_ENDPOINT"] = settings.langsmith_endpoint
    os.environ["LANGSMITH_API_KEY"] = settings.langsmith_api_key
    os.environ["LANGSMITH_PROJECT"] = settings.langsmith_project
    
    print(f"[LangSmith] Initialized with project: {settings.langsmith_project}")
    print(f"[LangSmith] Endpoint: {settings.langsmith_endpoint}")
    
    try:
        from langsmith import Client
        # Client will use environment variables - no need to pass endpoint
        client = Client(api_key=settings.langsmith_api_key)
        print("[LangSmith] ✅ Client successfully created")
        return client
    except Exception as e:
        print(f"[LangSmith] Error initializing client: {e}")
        print("[LangSmith] Note: LangSmith tracing may still work via environment variables")
        return None
    except Exception as e:
        print(f"[LangSmith] Error initializing client: {str(e)}")
        return None


def init_openai():
    """
    Initialize OpenAI API key
    
    Sets the OpenAI API key from environment variables for use with LangChain
    """
    
    if not settings.openai_api_key:
        print("[OpenAI] No API key configured")
        return False
    
    os.environ["OPENAI_API_KEY"] = settings.openai_api_key
    print("[OpenAI] API key configured successfully")
    return True


# Initialize on module import
langsmith_client = init_langsmith()
openai_ready = init_openai()
