"""
Reading Evaluation Tool
Analyzes reading quality and classifies reader level
"""
from typing import Dict, Any


class ReadingEvaluationTool:
    """Tool for evaluating reading quality and classifying reader level"""
    
    def evaluate_reading(self, text: str) -> dict:
        """
        Analyze reading quality and classify reader level
        
        Args:
            text: Text to evaluate for reading quality
            
        Returns:
            Dictionary with reading evaluation results
        """
        print(f"TOOL: Evaluating reading quality for text: {text[:100]}...")
        
        try:
            # Analyze text characteristics
            sentences = [s.strip() for s in text.split('.') if s.strip()]
            words = text.lower().split()
            total_words = len(words)
            total_sentences = len(sentences)
            
            # Calculate metrics
            avg_word_length = sum(len(w) for w in words) / max(total_words, 1)
            avg_sentence_length = total_words / max(total_sentences, 1)
            
            # Readability score (Flesch-Kincaid style approximation)
            # Based on word complexity and sentence length
            complexity_score = 0
            
            # Factor 1: Average sentence length (ideal: 10-15 words)
            if avg_sentence_length < 10:
                complexity_score += 1  # Too simple
            elif avg_sentence_length > 20:
                complexity_score += 2  # Complex
            
            # Factor 2: Average word length (ideal: 4-5 characters)
            if avg_word_length < 4:
                complexity_score += 1  # Too simple
            elif avg_word_length > 6:
                complexity_score += 2  # Complex
            
            # Factor 3: Sentence count (consistency)
            if total_sentences < 2:
                complexity_score += 1
            
            # Classify reader level
            if complexity_score <= 2:
                level = "Good Reader"
                score = 85
            elif complexity_score <= 4:
                level = "Average Reader"
                score = 70
            else:
                level = "Bad Reader"
                score = 50
            
            # Generate feedback
            if level == "Good Reader":
                feedback = f"Your text has clear structure with {total_sentences} well-formed sentences and appropriate word length."
            elif level == "Average Reader":
                feedback = f"Your text requires moderate reading effort. Consider simplifying sentence structure or word choice."
            else:
                feedback = f"Your text is challenging to read. Simplify sentences (avg {avg_sentence_length:.1f} words) and use clearer vocabulary."
            
            return {
                "success": True,
                "level": level,
                "score": score,
                "feedback": feedback,
                "details": {
                    "total_sentences": total_sentences,
                    "avg_sentence_length": round(avg_sentence_length, 2),
                    "avg_word_length": round(avg_word_length, 2),
                    "complexity_score": complexity_score
                }
            }
        
        except Exception as e:
            print(f"ERROR_READING_EVALUATION: {e}")
            return {
                "success": False,
                "level": "Unknown",
                "score": 0,
                "feedback": str(e),
                "details": {}
            }
