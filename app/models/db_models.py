"""Database Models - Table Definitions

Defines SQLAlchemy ORM models for:
1. Evaluation - Stores comprehensive evaluation results
2. GrammarQuestion - Stores generated grammar questions
3. Passage - Stores generated comprehension passages
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Numeric, JSON
from app.database import Base


# ============================================================================
# Evaluation Model - Comprehensive Text Evaluation Results
# ============================================================================
class Evaluation(Base):
    """Model for storing text evaluation results across 5 dimensions"""
    
    __tablename__ = "evaluations"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Input
    passage = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Grammar Evaluation (5 fields)
    grammar_accuracy_score = Column(Numeric(5, 2), nullable=True)
    grammar_error_count = Column(Integer, nullable=True)
    grammar_feedback = Column(Text, nullable=True)
    
    # Pronunciation Evaluation (2 fields)
    pronunciation_score = Column(Numeric(5, 2), nullable=True)
    pronunciation_feedback = Column(Text, nullable=True)
    
    # Reading Level Evaluation (1 field)
    reading_level = Column(String(50), nullable=True)
    
    # Vocabulary Analysis (3 fields)
    vocabulary_score = Column(Numeric(5, 2), nullable=True)
    unique_words_count = Column(Integer, nullable=True)
    vocabulary_feedback = Column(Text, nullable=True)
    
    # Structure Validation (3 fields)
    structure_valid = Column(Boolean, nullable=True)
    sentence_count = Column(Integer, nullable=True)
    structure_feedback = Column(Text, nullable=True)


# ============================================================================
# GrammarQuestion Model - Generated Grammar Questions
# ============================================================================
class GrammarQuestion(Base):
    """Model for storing generated grammar multiple-choice questions"""
    
    __tablename__ = "grammar_questions"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Question Content
    topic = Column(String(255), index=True)
    difficulty = Column(String(50))
    question_text = Column(Text, nullable=False)
    
    # Options and Answer (stored as JSON)
    options = Column(JSON, nullable=True)  # List of answer options
    correct_answer = Column(String(10), nullable=True)  # A, B, C, D
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, index=True)


# ============================================================================
# Passage Model - Generated Comprehension Passages
# ============================================================================
class Passage(Base):
    """Model for storing generated comprehension passages"""
    
    __tablename__ = "passages"
    
    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Passage Content
    topic = Column(String(255), index=True)
    difficulty = Column(String(50))
    content = Column(Text, nullable=False)
    
    # Embedded Questions (stored as JSON)
    embedded_questions = Column(JSON, nullable=True)  # Questions within passage
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
