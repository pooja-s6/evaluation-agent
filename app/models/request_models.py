"""
Request models for the AI Agent Evaluation System
"""
from pydantic import BaseModel, Field
from typing import Optional


class AdminQBRequest(BaseModel):
    """Request model for Admin Question Bank endpoint"""
    count: int = Field(..., ge=1, le=100, description="Number of questions to generate")
    topic: Optional[str] = Field(default="General", description="Topic for questions/passages")
    difficulty: Optional[str] = Field(default="intermediate", description="Difficulty level: beginner, intermediate, advanced")


class EvaluationRequest(BaseModel):
    """Request model for Evaluation endpoint"""
    passage: str = Field(..., description="Passage to be evaluated")
    include_all: Optional[bool] = Field(default=True, description="Include all evaluation metrics")
