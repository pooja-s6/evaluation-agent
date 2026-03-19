"""Admin Service - Question and Passage Generation Logic

This service handles:
    1. Grammar question generation + DB persistence
    2. Passage generation for evaluation + DB persistence

Pattern: Service calls Tools which call LLM, then saves to DB
"""

from typing import Dict, Any
import json
from sqlalchemy.orm import Session
from app.tools.grammar_question_generator import generate_grammar_mcqs
from app.tools.passage_generator import generate_comprehension_passages
from app.models.db_models import GrammarQuestion, Passage


class AdminService:
    """Service for admin operations - generates educational content and persists to DB"""
    
    def generate_grammar_questions(
        self,
        db: Session,
        count: int,
        topic: str = "General Grammar",
        difficulty: str = "intermediate"
    ) -> Dict[str, Any]:
        """Generate grammar multiple-choice questions and save to database
        
        Args:
            db: Database session for persistence
            count: Number of questions (1-100)
            topic: Grammar topic (e.g., "Tenses", "Pronouns")
            difficulty: Level - beginner | intermediate | advanced
            
        Returns:
            Dict with:
                - success: bool
                - type: "grammar"
                - count: int (actual count generated)
                - items: List of questions with IDs
                - error: str (if failed)
        """
        print(f"SERVICE: Generating {count} {difficulty} grammar questions for topic: {topic}")
        
        # Validate input range
        if count < 1 or count > 100:
            return {
                "success": False,
                "error": "Count must be between 1 and 100"
            }
        
        # Validate and normalize difficulty level
        if difficulty not in ["beginner", "intermediate", "advanced"]:
            difficulty = "intermediate"
        
        try:
            # Call tool to generate questions (Tool calls LLM)
            result_json = generate_grammar_mcqs(topic, difficulty, count)
            result = json.loads(result_json)
            
            questions = result.get("questions", [])
            saved_questions = []
            
            # Save each question to database
            for question_data in questions:
                db_question = GrammarQuestion(
                    topic=topic,
                    difficulty=difficulty,
                    question_text=question_data.get("question_text", ""),
                    options=question_data.get("options", []),
                    correct_answer=question_data.get("correct_answer", "")
                )
                db.add(db_question)
                db.flush()  # Get the ID before commit
                
                # Add ID to the response
                question_data["id"] = db_question.id
                saved_questions.append(question_data)
            
            db.commit()
            print(f"✅ Saved {len(saved_questions)} grammar questions to database")
            
            return {
                "success": True,
                "type": "grammar",
                "count": len(saved_questions),
                "items": saved_questions
            }
        
        except Exception as e:
            db.rollback()
            print(f"ERROR_GENERATE_GRAMMAR: {e}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def generate_passages(
        self,
        db: Session,
        count: int,
        topic: str = "General Knowledge",
        difficulty: str = "intermediate"
    ) -> Dict[str, Any]:
        """Generate comprehension passages and save to database
        
        Args:
            db: Database session for persistence
            count: Number of passages (1-100)
            topic: Passage topic (e.g., "Science", "History")
            difficulty: Level - beginner | intermediate | advanced
            
        Returns:
            Dict with:
                - success: bool
                - type: "passage"
                - count: int (actual count generated)
                - items: List of passages with IDs
                - error: str (if failed)
        """
        print(f"SERVICE: Generating {count} {difficulty} passages for topic: {topic}")
        
        # Validate input range
        if count < 1 or count > 100:
            return {
                "success": False,
                "error": "Count must be between 1 and 100"
            }
        
        # Validate and normalize difficulty level
        if difficulty not in ["beginner", "intermediate", "advanced"]:
            difficulty = "intermediate"
        
        try:
            # Call tool to generate passages (Tool calls LLM)
            result_json = generate_comprehension_passages(topic, difficulty, count)
            result = json.loads(result_json)
            
            passages = result.get("questions", [])
            saved_passages = []
            
            # Save each passage to database
            for passage_data in passages:
                db_passage = Passage(
                    topic=topic,
                    difficulty=difficulty,
                    content=passage_data.get("passage_text", ""),
                    embedded_questions=passage_data.get("questions", [])
                )
                db.add(db_passage)
                db.flush()  # Get the ID before commit
                
                # Add ID to the response
                passage_data["id"] = db_passage.id
                saved_passages.append(passage_data)
            
            db.commit()
            print(f"✅ Saved {len(saved_passages)} passages to database")
            
            return {
                "success": True,
                "type": "passage",
                "count": len(saved_passages),
                "items": saved_passages
            }
        
        except Exception as e:
            db.rollback()
            print(f"ERROR_GENERATE_PASSAGES: {e}")
            return {
                "success": False,
                "error": str(e)
            }
