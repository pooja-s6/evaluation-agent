"""FastAPI Application Entry Point - AI Agent Evaluation System

Architecture:
    Client → Routes → Services → Agents → Tools

This application provides two main functionalities:
    1. Admin: Generate grammar questions and passages
    2. Evaluation: Comprehensive text evaluation (5 dimensions)
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import admin_routes, evaluation_routes
from app.utils.langsmith_init import init_langsmith, init_openai
from app.database import create_tables

# ============================================================================
# Initialize External Services
# ============================================================================
init_langsmith()  # Initialize LangSmith for request tracing
init_openai()     # Initialize OpenAI API credentials

# ============================================================================
# Create FastAPI Application
# ============================================================================
app = FastAPI(
    title="AI Agent Evaluation System",
    description="Admin question generation and text evaluation system",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ============================================================================
# Middleware Configuration - CORS
# ============================================================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Allow all origins
    allow_credentials=True,      # Allow credentials
    allow_methods=["*"],        # Allow all HTTP methods
    allow_headers=["*"],        # Allow all headers
)

# ============================================================================
# Include Route Routers
# ============================================================================
app.include_router(admin_routes.router)      # Admin: /api/v1/admin
app.include_router(evaluation_routes.router) # Evaluation: /api/v1


# ============================================================================
# Startup Events
# ============================================================================
@app.on_event("startup")
async def startup_event():
    """Initialize database tables on startup"""
    print("APP: Starting database initialization...")
    if create_tables():
        print("APP: ✅ Database ready")
    else:
        print("APP: ❌ Database initialization failed")


# ============================================================================
# Endpoints
# ============================================================================

@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "AI Agent Evaluation System",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "System is running"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
