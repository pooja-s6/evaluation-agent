"""Evaluation Routes - Text Assessment Endpoints with DB Persistence

Endpoints:
    POST /api/v1/evaluation    - Evaluate text across 5 dimensions + save to DB

5 Evaluation Dimensions:
    1. Grammar      - Accuracy, errors, and feedback
    2. Pronunciation- Phonetic clarity and language flow
    3. Reading      - Reader level classification (Good/Average/Bad)
    4. Vocabulary   - Richness via Type-Token Ratio (TTR)
    5. Structure    - Sentence organization and paragraph validity

Pattern: Route → Service → Agents → Tools → LLM → Database
"""

from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from app.models.request_models import EvaluationRequest
from app.models.response_models import EvaluationResponse
from app.services.evaluation_service import EvaluationService
from app.database import get_db

# ============================================================================
# Router Configuration
# ============================================================================
router = APIRouter(prefix="/api/v1", tags=["Evaluation"])
service = EvaluationService()


# ============================================================================
# Endpoints
# ============================================================================

@router.post("/evaluation", response_model=EvaluationResponse, status_code=status.HTTP_200_OK)
async def evaluate_passage(request: EvaluationRequest, db: Session = Depends(get_db)) -> EvaluationResponse:
    """Comprehensive text evaluation across 5 dimensions and save to database
    
    Endpoint: POST /api/v1/evaluation
    
    Request body:
        {
            "passage": "Your text to evaluate...",
            "include_all": true
        }
    
    Evaluates text across 5 dimensions:
        1. Grammar      - Checks accuracy and errors
        2. Pronunciation- Assesses phonetic characteristics
        3. Reading      - Classifies reader level
        4. Vocabulary   - Measures word richness (TTR)
        5. Structure    - Validates sentence organization
    
    Returns:
        {
            "message": "Evaluation completed successfully",
            "data": {
                "id": int,  # Database ID
                "grammar": {accuracy_score, error_count, feedback},
                "pronunciation": {score, feedback},
                "reading": {level},
                "vocabulary": {score, unique_words},
                "structure": {valid, sentence_count, feedback}
            }
        }
    """
    print(f"ROUTE: Received evaluation request for passage of length {len(request.passage)}")
    
    try:
        # Call service to evaluate passage across all 5 dimensions and save to DB
        result = service.evaluate_passage(
            db=db,
            passage=request.passage,
            include_all=request.include_all
        )
        
        # Check if evaluation was successful
        if not result.get("success"):
            return EvaluationResponse(
                message=result.get("error", "Failed to evaluate passage"),
                data={}
            )
        
        # Return comprehensive evaluation response with all 5 dimensions
        return EvaluationResponse(
            message="Evaluation completed successfully",
            data=result.get("data", {})
        )
    
    except Exception as e:
        print(f"ERROR_EVALUATION_ROUTE: {e}")
        return EvaluationResponse(
            message=f"Error evaluating passage: {str(e)}",
            data={}
        )
