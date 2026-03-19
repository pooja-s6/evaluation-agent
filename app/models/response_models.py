"""
Response models for the AI Agent Evaluation System
"""
from pydantic import BaseModel
from typing import List, Dict, Any, Optional


class GrammarQuestion(BaseModel):
    """Model for a single grammar question"""
    id: int
    question: str
    options: List[str]
    correct_answer: str
    difficulty: str


class QuestionBankResponse(BaseModel):
    """Response model for Question Bank generation"""
    message: str
    status: str
    data: Dict[str, Any]


class Passage(BaseModel):
    """Model for a passage"""
    id: int
    content: str
    difficulty: str


class GrammarEvaluation(BaseModel):
    """Grammar evaluation result"""
    score: float
    errors_found: int
    feedback: str
    error_details: List[str]


class PronunciationEvaluation(BaseModel):
    """Pronunciation evaluation result"""
    score: float
    clarity: float
    feedback: str


class ReadingEvaluation(BaseModel):
    """Reading evaluation result"""
    classification: str
    score: float
    feedback: str


class VocabularyEvaluation(BaseModel):
    """Vocabulary analysis result"""
    score: float
    unique_words: int
    feedback: str


class StructureEvaluation(BaseModel):
    """Structure validation result"""
    valid: bool
    sentence_count: int
    feedback: str


class StandardResponse(BaseModel):
    """Standard API response format"""
    message: str
    status: str
    data: Dict[str, Any]


class EvaluationResponse(BaseModel):
    """Complete evaluation response"""
    message: str
    data: Dict[str, Any]


class VocabularyAnalysis(BaseModel):
    """Vocabulary richness analysis result"""
    score: float
    unique_words: int
    total_words: int
    diversity_ratio: float


class StructureValidation(BaseModel):
    """Structure validation result"""
    is_valid: bool
    issues_found: int
    feedback: str
    details: List[str]


class EvaluationResponse(BaseModel):
    """Response model for Evaluation endpoint - Simple and flexible"""
    message: str
    data: Dict[str, Any]
