"""
Grammar Evaluation Tool
Evaluates grammatical correctness of provided text
"""
from langchain_openai import ChatOpenAI
from pydantic import BaseModel
from typing import List
import os
from dotenv import load_dotenv
import json

load_dotenv()


class GrammarError(BaseModel):
    """Individual grammar error"""
    position: int
    error_type: str
    description: str
    suggestion: str


class GrammarEvaluationResult(BaseModel):
    """Grammar evaluation result"""
    accuracy_score: int
    error_count: int
    errors: List[GrammarError]
    feedback: str


class EvaluationGrammarTool:
    """Tool for evaluating grammar in text"""
    
    def __init__(self):
        """Initialize the grammar evaluation tool"""
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.3,
            max_tokens=1000
        )
    
    def evaluate_grammar(self, text: str) -> dict:
        """
        Evaluate grammatical correctness of text
        
        Args:
            text: Text to evaluate for grammar
            
        Returns:
            Dictionary with grammar evaluation results
        """
        print(f"TOOL: Evaluating grammar for text: {text[:100]}...")
        
        prompt = f"""Analyze the grammar in this text and provide structured feedback:

Text: "{text}"

Provide your response in this JSON format:
{{
    "accuracy_score": <0-100>,
    "error_count": <number>,
    "errors": [
        {{"position": <char_position>, "error_type": "<type>", "description": "<desc>", "suggestion": "<fix>"}}
    ],
    "feedback": "<brief feedback>"
}}

Only return JSON, no other text."""
        
        try:
            response = self.llm.invoke(prompt)
            result_text = response.content.strip()
            
            # Parse JSON response
            result = json.loads(result_text)
            
            return {
                "success": True,
                "accuracy_score": result.get("accuracy_score", 0),
                "error_count": result.get("error_count", 0),
                "errors": result.get("errors", []),
                "feedback": result.get("feedback", "")
            }
        
        except json.JSONDecodeError as e:
            print(f"ERROR_GRAMMAR_PARSE: {e}")
            return {
                "success": False,
                "accuracy_score": 0,
                "error_count": 0,
                "errors": [],
                "feedback": "Could not parse grammar evaluation"
            }
        
        except Exception as e:
            print(f"ERROR_GRAMMAR_EVALUATION: {e}")
            return {
                "success": False,
                "accuracy_score": 0,
                "error_count": 0,
                "errors": [],
                "feedback": str(e)
            }
