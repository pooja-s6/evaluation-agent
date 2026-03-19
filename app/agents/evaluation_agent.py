"""Evaluation Agent - Passage Assessment Orchestrator

Purpose:
    Intelligent agent that coordinates 5 specialized evaluation tools
    to provide comprehensive analysis of text passages.

Architecture:
    Evaluation Request → Agent → 5 Tools (Parallel Execution) → Aggregated Response

Key Responsibilities:
    1. Input validation and passage processing
    2. Tool orchestration (grammar, pronunciation, reading, vocabulary, structure)
    3. Result aggregation and formatting
    4. Error handling and logging

5 Evaluation Dimensions:
    1. Grammar      - Syntactic correctness, error detection, feedback
    2. Pronunciation- Phonetic characteristics, oral delivery quality
    3. Reading      - Target reader level classification
    4. Vocabulary   - Word diversity and richness measurement
    5. Structure    - Sentence organization and paragraph validity

Agent Pattern:
    ✓ Tool composition: Initializes 5 specialized tools
    ✓ Orchestration: Coordinates tool invocation
    ✓ Aggregation: Combines results into unified format
    ✓ Error recovery: Handles exceptions gracefully
"""

from typing import Dict, Any
from app.tools.evaluation_grammar_tool import EvaluationGrammarTool
from app.tools.evaluation_pronunciation_tool import PronunciationEvaluationTool
from app.tools.evaluation_reading_tool import ReadingEvaluationTool
from app.tools.evaluation_vocabulary_tool import VocabularyAnalyzerTool
from app.tools.evaluation_structure_tool import StructureValidatorTool


class EvaluationAgent:
    """Agent orchestrating 5 evaluation tools for comprehensive passage analysis
    
    Coordinates the execution of multiple evaluation tools in sequence,
    aggregating their results into a unified response structure suitable
    for API consumption.
    """
    
    # ========================================================================
    # Initialization
    # ========================================================================
    
    def __init__(self):
        """Initialize the evaluation agent with 5 specialized tools
        
        Each tool is instantiated with LLM integration to provide
        specialized analysis in its respective domain.
        """
        self.grammar_tool = EvaluationGrammarTool()
        self.pronunciation_tool = PronunciationEvaluationTool()
        self.reading_tool = ReadingEvaluationTool()
        self.vocabulary_tool = VocabularyAnalyzerTool()
        self.structure_tool = StructureValidatorTool()
    
    # ========================================================================
    # Public Methods
    # ========================================================================
    
    def evaluate(self, passage: str) -> Dict[str, Any]:
        """Perform comprehensive evaluation of a passage across 5 dimensions
        
        Orchestrates all evaluation tools to analyze text from multiple
        perspectives, providing detailed feedback on:
        - Grammar accuracy and error analysis
        - Pronunciation characteristics and language flow
        - Reading level classification
        - Vocabulary richness and word diversity
        - Structural organization and sentence validity
        
        Args:
            passage (str): Text passage to evaluate (minimum 10 characters)
        
        Returns:
            Dict[str, Any]: Evaluation result with structure:
                {
                    "success": bool,
                    "data": {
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
        print(f"AGENT: Starting comprehensive evaluation of passage length {len(passage)}")
        
        # ====================================================================
        # Input Validation - Ensure passage meets minimum requirements
        # ====================================================================
        if not passage or len(passage.strip()) < 10:
            error_msg = "Passage must be at least 10 characters long"
            print(f"ERROR_EVALUATION_AGENT: Validation failed - {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }
        
        try:
            # ================================================================
            # Execute Evaluations - Call all 5 specialized tools
            # ================================================================
            print("AGENT: Invoking 5 evaluation tools...")
            
            # Tool 1: Grammar evaluation
            grammar_result = self.grammar_tool.evaluate_grammar(passage)
            print("AGENT: ✓ Grammar evaluation completed")
            
            # Tool 2: Pronunciation evaluation
            pronunciation_result = self.pronunciation_tool.evaluate_pronunciation(passage)
            print("AGENT: ✓ Pronunciation evaluation completed")
            
            # Tool 3: Reading level evaluation
            reading_result = self.reading_tool.evaluate_reading(passage)
            print("AGENT: ✓ Reading level evaluation completed")
            
            # Tool 4: Vocabulary analysis
            vocabulary_result = self.vocabulary_tool.analyze_vocabulary(passage)
            print("AGENT: ✓ Vocabulary analysis completed")
            
            # Tool 5: Structure validation
            structure_result = self.structure_tool.validate_structure(passage)
            print("AGENT: ✓ Structure validation completed")
            
            print("AGENT: All 5 evaluations completed successfully")
            
            # ================================================================
            # Aggregate Results - Format for API response
            # ================================================================
            return {
                "success": True,
                "data": {
                    "grammar": {
                        "accuracy_score": grammar_result.get("accuracy_score", 0),
                        "error_count": grammar_result.get("error_count", 0),
                        "feedback": grammar_result.get("feedback", "")
                    },
                    "pronunciation": {
                        "score": pronunciation_result.get("score", 0),
                        "feedback": pronunciation_result.get("feedback", "")
                    },
                    "reading": {
                        "level": reading_result.get("level", "Unknown")
                    },
                    "vocabulary": {
                        "score": vocabulary_result.get("score", 0),
                        "unique_words": vocabulary_result.get("unique_words", 0)
                    },
                    "structure": {
                        "valid": structure_result.get("valid", False),
                        "sentence_count": structure_result.get("sentence_count", 0),
                        "feedback": structure_result.get("feedback", "")
                    }
                }
            }
        
        except Exception as e:
            error_msg = f"Evaluation error: {str(e)}"
            print(f"ERROR_EVALUATION_AGENT: {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }
    
    def execute(self, task: str, **kwargs) -> Dict[str, Any]:
        """
        Execute evaluation tasks
        
        Args:
            task: Type of task to execute
            **kwargs: Additional arguments for the task
            
        Returns:
            Task execution result
        """
        if task == "evaluate_passage":
            passage = kwargs.get("passage", "")
            result = self.evaluate(passage)
            return result.get("data", {}) if result.get("success") else {"error": result.get("error")}
        
        return {"error": "Unknown task"}
