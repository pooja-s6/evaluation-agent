"""Evaluation Service - Text Assessment Orchestration

Purpose:
    Comprehensive service that orchestrates 5 different evaluation tools
    to provide detailed analysis of text across multiple dimensions.

Architecture:
    Input (passage) → Service Layer → 5 Evaluation Tools → Output → DB Save

5 Evaluation Dimensions:
    1. Grammar      - Accuracy score, error count, and corrective feedback
    2. Pronunciation- Phonetic score and language flow assessment
    3. Reading      - Reader level classification (Good/Average/Bad Reader)
    4. Vocabulary   - Richness score via Type-Token Ratio (TTR)
    5. Structure    - Validity check, sentence count, organization feedback

Pattern: Clean Service Layer with Tool Composition + Database Persistence
    ✓ Single responsibility: Orchestrate evaluation tools
    ✓ Tool abstraction: Methods delegate to specialized tools
    ✓ Error handling: Graceful handling with detailed logging
    ✓ Response formatting: Standardized Dict output for API layer
    ✓ Database persistence: Saves results to PostgreSQL
"""

from typing import Dict, Any
from sqlalchemy.orm import Session
from app.tools.evaluation_grammar_tool import EvaluationGrammarTool
from app.tools.evaluation_pronunciation_tool import PronunciationEvaluationTool
from app.tools.evaluation_reading_tool import ReadingEvaluationTool
from app.tools.evaluation_vocabulary_tool import VocabularyAnalyzerTool
from app.tools.evaluation_structure_tool import StructureValidatorTool
from app.models.db_models import Evaluation


class EvaluationService:
    """Orchestrates 5 evaluation tools for comprehensive text analysis + DB persistence
    
    Provides unified interface for evaluating text passages across:
    - Grammar accuracy
    - Pronunciation characteristics
    - Reading level
    - Vocabulary richness
    - Structural organization
    """
    
    # ========================================================================
    # Initialization
    # ========================================================================
    
    def __init__(self):
        """Initialize all 5 evaluation tools
        
        Each tool is instantiated with LLM integration for specialized
        analysis. Tools are stored as instance attributes for reuse
        across multiple evaluation calls.
        """
        self.grammar_tool = EvaluationGrammarTool()
        self.pronunciation_tool = PronunciationEvaluationTool()
        self.reading_tool = ReadingEvaluationTool()
        self.vocabulary_tool = VocabularyAnalyzerTool()
        self.structure_tool = StructureValidatorTool()
    
    # ========================================================================
    # Helper Methods - Type-Safe Conversions
    # ========================================================================
    
    @staticmethod
    def safe_float(value, default=0.0):
        """Safely convert value to float"""
        try:
            if value is None:
                return default
            return float(value)
        except (ValueError, TypeError):
            return default
    
    @staticmethod
    def safe_int(value, default=0):
        """Safely convert value to int"""
        try:
            if value is None:
                return default
            return int(value)
        except (ValueError, TypeError):
            return default
    
    @staticmethod
    def safe_bool(value, default=False):
        """Safely convert value to bool"""
        try:
            if value is None:
                return default
            if isinstance(value, bool):
                return value
            if isinstance(value, str):
                return value.lower() in ('true', '1', 'yes')
            return bool(value)
        except (ValueError, TypeError):
            return default
    
    # ========================================================================
    # Public Methods
    # ========================================================================
    
    def evaluate_passage(self, db: Session, passage: str, include_all: bool = True) -> Dict[str, Any]:
        """Evaluate passage across all 5 dimensions and save to DB
        
        Main orchestration method that coordinates all evaluation tools,
        aggregates results into a unified response structure, and persists
        to database.
        
        Args:
            db: Database session for persistence
            passage (str): Text passage to evaluate (minimum 10 characters)
            include_all (bool): Whether to include all evaluation metrics
                               (default: True for comprehensive evaluation)
        
        Returns:
            Dict[str, Any]: Response dictionary with structure:
                {
                    "success": bool,
                    "data": {
                        "id": int,  # Database ID
                        "grammar": {...},
                        "pronunciation": {...},
                        "reading": {...},
                        "vocabulary": {...},
                        "structure": {...}
                    }
                }
                or on error:
                {
                    "success": False,
                    "error": "Error message"
                }
        
        Raises:
            Caught exceptions are logged and returned in error dict
        """
        print(f"SERVICE: Starting comprehensive evaluation for passage length: {len(passage)}")
        
        # ====================================================================
        # Input Validation - Ensure passage meets minimum requirements
        # ====================================================================
        if not passage or len(passage.strip()) < 10:
            error_msg = "Passage must be at least 10 characters long"
            print(f"ERROR_EVALUATION_SERVICE: {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }
        
        try:
            # ================================================================
            # Execute All Evaluations - Call 5 evaluation tools
            # ================================================================
            grammar_result = self._evaluate_grammar(passage)
            pronunciation_result = self._evaluate_pronunciation(passage)
            reading_result = self._evaluate_reading(passage)
            vocabulary_result = self._evaluate_vocabulary(passage)
            structure_result = self._evaluate_structure(passage)
            
            print("SERVICE: Evaluation completed successfully for all 5 dimensions")
            
            # ================================================================
            # Save to Database - Persist evaluation results
            # ================================================================
            db_evaluation = Evaluation(
                passage=passage,
                # Grammar (3 fields)
                grammar_accuracy_score=self.safe_float(grammar_result.get("accuracy_score")),
                grammar_error_count=self.safe_int(grammar_result.get("error_count")),
                grammar_feedback=str(grammar_result.get("feedback", "")),
                # Pronunciation (2 fields)
                pronunciation_score=self.safe_float(pronunciation_result.get("score")),
                pronunciation_feedback=str(pronunciation_result.get("feedback", "")),
                # Reading (1 field)
                reading_level=str(reading_result.get("level", "")),
                # Vocabulary (3 fields)
                vocabulary_score=self.safe_float(vocabulary_result.get("score")),
                unique_words_count=self.safe_int(vocabulary_result.get("unique_words_count")),
                vocabulary_feedback=str(vocabulary_result.get("feedback", "")),
                # Structure (3 fields)
                structure_valid=self.safe_bool(structure_result.get("valid")),
                sentence_count=self.safe_int(structure_result.get("sentence_count")),
                structure_feedback=str(structure_result.get("feedback", ""))
            )
            
            db.add(db_evaluation)
            db.commit()
            db.refresh(db_evaluation)
            
            print(f"✅ Saved evaluation (ID: {db_evaluation.id}) to database")
            
            # ================================================================
            # Return Success Response - Aggregated results with ID
            # ================================================================
            return {
                "success": True,
                "data": {
                    "id": db_evaluation.id,
                    "grammar": grammar_result,
                    "pronunciation": pronunciation_result,
                    "reading": reading_result,
                    "vocabulary": vocabulary_result,
                    "structure": structure_result
                }
            }
        
        except Exception as e:
            db.rollback()
            error_msg = f"Evaluation error: {str(e)}"
            print(f"ERROR_EVALUATION_SERVICE: {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }
    
    # ========================================================================
    # Private Methods - Individual Evaluation Coordinators
    # ========================================================================
    
    def _evaluate_grammar(self, passage: str) -> Dict[str, Any]:
        """Evaluate grammar accuracy and provide feedback
        
        Uses grammar evaluation tool to analyze syntactic correctness,
        identify errors, and provide constructive feedback.
        
        Args:
            passage (str): Text to analyze for grammar
        
        Returns:
            Dict[str, Any]: Grammar evaluation result with:
                - accuracy_score: Float 0-100 representing grammar quality
                - error_count: Number of grammatical errors detected
                - feedback: Textual guidance for improvement
        """
        print("SERVICE: Executing grammar evaluation tool...")
        result = self.grammar_tool.evaluate_grammar(passage)
        
        return {
            "accuracy_score": result.get("accuracy_score", 0),
            "error_count": result.get("error_count", 0),
            "feedback": result.get("feedback", "")
        }
    
    def _evaluate_pronunciation(self, passage: str) -> Dict[str, Any]:
        """Evaluate pronunciation characteristics and phonetic clarity
        
        Uses pronunciation tool to assess text characteristics that
        would affect oral delivery, phonetic flow, and clarity.
        
        Args:
            passage (str): Text to analyze for pronunciation
        
        Returns:
            Dict[str, Any]: Pronunciation evaluation result with:
                - score: Float 0-100 representing pronunciation quality
                - feedback: Guidance on phonetic aspects
        """
        print("SERVICE: Executing pronunciation evaluation tool...")
        result = self.pronunciation_tool.evaluate_pronunciation(passage)
        
        return {
            "score": result.get("score", 0),
            "feedback": result.get("feedback", "")
        }
    
    def _evaluate_reading(self, passage: str) -> Dict[str, Any]:
        """Classify reading level required for passage comprehension
        
        Uses reading level tool to categorize text difficulty
        as suitable for different reader profiles.
        
        Args:
            passage (str): Text to analyze for reading level
        
        Returns:
            Dict[str, Any]: Reading level result with:
                - level: String classification (Good Reader/Average Reader/Bad Reader)
        """
        print("SERVICE: Executing reading level evaluation tool...")
        result = self.reading_tool.evaluate_reading(passage)
        
        return {
            "level": result.get("level", "Unknown")
        }
    
    def _evaluate_vocabulary(self, passage: str) -> Dict[str, Any]:
        """Analyze vocabulary richness using Type-Token Ratio (TTR)
        
        Uses vocabulary tool to measure word diversity and richness,
        calculating the ratio of unique words to total words.
        
        Args:
            passage (str): Text to analyze for vocabulary richness
        
        Returns:
            Dict[str, Any]: Vocabulary analysis result with:
                - score: Float 0-100 representing vocabulary richness
                - unique_words: Count of distinct words in passage
                - feedback: Suggestions for vocabulary improvement
        """
        print("SERVICE: Executing vocabulary analysis tool...")
        result = self.vocabulary_tool.analyze_vocabulary(passage)
        
        return {
            "score": result.get("score", 0),
            "unique_words": result.get("unique_words", 0),
            "feedback": result.get("feedback", "")
        }
    
    def _evaluate_structure(self, passage: str) -> Dict[str, Any]:
        """Validate sentence organization and paragraph structure
        
        Uses structure tool to check sentence construction validity
        and overall paragraph organization and coherence.
        
        Args:
            passage (str): Text to validate for structural integrity
        
        Returns:
            Dict[str, Any]: Structure validation result with:
                - valid: Boolean indicating if structure is valid
                - sentence_count: Number of sentences identified
                - feedback: Notes on structural issues or strengths
        """
        print("SERVICE: Executing structure validation tool...")
        result = self.structure_tool.validate_structure(passage)
        
        return {
            "valid": result.get("valid", False),
            "sentence_count": result.get("sentence_count", 0),
            "feedback": result.get("feedback", "")
        }

