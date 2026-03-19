"""Admin Routes - Question and Passage Generation Endpoints with DB Persistence

Endpoints:
    POST /api/v1/admin/qb/grammar    - Generate grammar questions + save to DB
    POST /api/v1/admin/qb/passage    - Generate comprehension passages + save to DB

Pattern: Route → Service → Tool → LLM → Database
"""

from fastapi import APIRouter, status, Depends
from pydantic import BaseModel, Field
from typing import Optional
from sqlalchemy.orm import Session
from app.models.response_models import StandardResponse
from app.services.admin_service import AdminService
from app.database import get_db

# ============================================================================
# Router Configuration
# ============================================================================
router = APIRouter(prefix="/api/v1/admin", tags=["Admin"])
service = AdminService()


# ============================================================================
# Request Models
# ============================================================================
class AdminQBRequest(BaseModel):
    """Request model for question bank and passage generation"""
    count: int = Field(..., ge=1, le=100, description="Number of items to generate (1-100)")
    topic: Optional[str] = Field(default="General", description="Topic for generation")
    difficulty: Optional[str] = Field(default="intermediate", description="Difficulty: beginner | intermediate | advanced")


# ============================================================================
# Endpoints
# ============================================================================

@router.post("/qb/grammar", response_model=StandardResponse, status_code=status.HTTP_200_OK)
async def generate_grammar_questions(request: AdminQBRequest, db: Session = Depends(get_db)) -> StandardResponse:
    """Generate grammar multiple-choice questions and save to database
    
    Endpoint: POST /api/v1/admin/qb/grammar
    
    Request body:
        {
            "count": 3,
            "topic": "Tenses",
            "difficulty": "intermediate"
        }
    
    Returns:
        {
            "message": "Successfully generated X grammar questions",
            "status": "success",
            "data": {"type": "grammar", "count": X, "items": [...]}
        }
    """
    print(f"ROUTE: Received grammar question generation request for {request.count} questions")
    
    try:
        # Call service to generate questions and save to DB
        result = service.generate_grammar_questions(
            db=db,
            count=request.count,
            topic=request.topic or "General Grammar",
            difficulty=request.difficulty or "intermediate"
        )
        
        # Check if generation was successful
        if not result.get("success"):
            return StandardResponse(
                message=result.get("error", "Failed to generate grammar questions"),
                status="error",
                data={}
            )
        
        # Return successful response
        return StandardResponse(
            message=f"Successfully generated {result.get('count')} grammar questions",
            status="success",
            data={
                "type": result.get("type"),
                "count": result.get("count"),
                "questions": result.get("items")
            }
        )
    
    except Exception as e:
        print(f"ERROR_GRAMMAR_ROUTE: {e}")
        return StandardResponse(
            message=f"Error generating grammar questions: {str(e)}",
            status="error",
            data={}
        )


@router.post("/qb/passage", response_model=StandardResponse, status_code=status.HTTP_200_OK)
async def generate_passage_evaluation(request: AdminQBRequest, db: Session = Depends(get_db)) -> StandardResponse:
    """Generate comprehension passages for evaluation and save to database
    
    Endpoint: POST /api/v1/admin/qb/passage
    
    Request body:
        {
            "count": 2,
            "topic": "Science",
            "difficulty": "beginner"
        }
    
    Returns:
        {
            "message": "Successfully generated X passages",
            "status": "success",
            "data": {"type": "passage", "count": X, "items": [...]}
        }
    """
    print(f"ROUTE: Received passage generation request for {request.count} passages")
    
    try:
        # Call service to generate passages and save to DB
        result = service.generate_passages(
            db=db,
            count=request.count,
            topic=request.topic or "General Knowledge",
            difficulty=request.difficulty or "intermediate"
        )
        
        # Check if generation was successful
        if not result.get("success"):
            return StandardResponse(
                message=result.get("error", "Failed to generate passages"),
                status="error",
                data={}
            )
        
        # Return successful response
        return StandardResponse(
            message=f"Successfully generated {result.get('count')} passages",
            status="success",
            data={
                "type": result.get("type"),
                "count": result.get("count"),
                "items": result.get("items")
            }
        )
    
    except Exception as e:
        print(f"ERROR_PASSAGE_ROUTE: {e}")
        return StandardResponse(
            message=f"Error generating passages: {str(e)}",
            status="error",
            data={}
        )
