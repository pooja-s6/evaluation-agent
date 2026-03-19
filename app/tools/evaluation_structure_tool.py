"""
Structure Validator Tool
Validates sentence and paragraph structure
"""
import re
from typing import Dict, Any, List


class StructureValidatorTool:
    """Tool for validating sentence and paragraph structure"""
    
    def validate_structure(self, text: str) -> dict:
        """
        Validate sentence and paragraph structure
        
        Args:
            text: Text to validate
            
        Returns:
            Dictionary with structure validation results
        """
        print(f"TOOL: Validating structure for text: {text[:100]}...")
        
        try:
            # Split into sentences
            sentences = [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]
            
            # Analyze structure
            sentence_count = len(sentences)
            validity_issues = []
            valid_sentences = 0
            
            for i, sentence in enumerate(sentences, 1):
                is_valid = self._validate_sentence(sentence)
                if is_valid:
                    valid_sentences += 1
                else:
                    validity_issues.append(f"Sentence {i}: {sentence[:50]}...")
            
            # Calculate validity percentage
            validity_percentage = (valid_sentences / max(sentence_count, 1)) * 100
            
            # Determine overall validity
            if validity_percentage >= 80:
                is_valid = True
                validity_rating = "Well structured"
            else:
                is_valid = False
                validity_rating = "Needs improvement"
            
            # Generate feedback
            if is_valid:
                feedback = f"Well structured sentences. {sentence_count} sentences with clear structure."
            else:
                feedback = f"Structure issues found. {len(validity_issues)} out of {sentence_count} sentences need improvement."
            
            # Paragraph analysis
            paragraphs = text.split('\n\n')
            paragraph_count = len([p for p in paragraphs if p.strip()])
            
            return {
                "success": True,
                "valid": is_valid,
                "sentence_count": sentence_count,
                "valid_sentences": valid_sentences,
                "validity_percentage": round(validity_percentage, 2),
                "feedback": feedback,
                "details": {
                    "validity_issues": validity_issues,
                    "paragraph_count": paragraph_count,
                    "avg_sentence_length": round(
                        sum(len(s.split()) for s in sentences) / max(sentence_count, 1), 2
                    )
                }
            }
        
        except Exception as e:
            print(f"ERROR_STRUCTURE_VALIDATION: {e}")
            return {
                "success": False,
                "valid": False,
                "sentence_count": 0,
                "valid_sentences": 0,
                "validity_percentage": 0,
                "feedback": str(e),
                "details": {}
            }
    
    def _validate_sentence(self, sentence: str) -> bool:
        """
        Validate a single sentence
        
        Args:
            sentence: Sentence to validate
            
        Returns:
            True if valid, False otherwise
        """
        if not sentence or len(sentence) < 3:
            return False
        
        # Check for capitalization at start
        if not sentence[0].isupper():
            return False
        
        # Check for ending punctuation
        valid_endings = sentence[-1] in '.!?'
        
        # Check for at least subject and verb pattern
        words = sentence.split()
        has_reasonable_length = len(words) >= 3
        
        # Check for both vowels and consonants (indicates real words)
        has_vowels = any(c.lower() in 'aeiou' for c in sentence)
        
        return valid_endings and has_reasonable_length and has_vowels
