"""
Vocabulary Richness Analyzer Tool
Measures diversity and richness of vocabulary in text
"""
from collections import Counter
from typing import Dict, Any, Set


class VocabularyAnalyzerTool:
    """Tool for analyzing vocabulary richness and diversity"""
    
    def __init__(self):
        """Initialize the vocabulary analyzer"""
        # Common stop words in English
        self.stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has',
            'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should', 'may',
            'might', 'must', 'can', 'it', 'this', 'that', 'these', 'those', 'i',
            'you', 'he', 'she', 'we', 'they', 'what', 'which', 'who', 'when',
            'where', 'why', 'how'
        }
    
    def analyze_vocabulary(self, text: str) -> dict:
        """
        Analyze vocabulary richness and diversity
        
        Args:
            text: Text to analyze for vocabulary
            
        Returns:
            Dictionary with vocabulary analysis results
        """
        print(f"TOOL: Analyzing vocabulary richness for text: {text[:100]}...")
        
        try:
            # Clean and tokenize text
            words = text.lower().split()
            filtered_words = [
                w.strip('.,!?;:"\'-') for w in words 
                if w.strip('.,!?;:"\'-') and w.strip('.,!?;:"\'-') not in self.stop_words
            ]
            
            total_words = len(words)
            unique_words = len(set(filtered_words))
            content_words = len(filtered_words)
            
            # Calculate Type-Token Ratio (TTR)
            # Higher TTR indicates more diverse vocabulary
            ttr = (unique_words / max(content_words, 1)) * 100
            
            # Word frequency analysis
            word_freq = Counter(filtered_words)
            most_common = word_freq.most_common(5)
            
            # Calculate vocabulary score
            # Based on TTR and unique word count
            if ttr >= 60:
                vocab_score = 95
                richness = "Excellent"
            elif ttr >= 50:
                vocab_score = 85
                richness = "Very Good"
            elif ttr >= 40:
                vocab_score = 75
                richness = "Good"
            elif ttr >= 30:
                vocab_score = 65
                richness = "Average"
            else:
                vocab_score = 55
                richness = "Limited"
            
            # Generate feedback
            feedback = f"Vocabulary {richness}. Using {unique_words} unique words out of {content_words} content words (TTR: {ttr:.1f}%)"
            
            return {
                "success": True,
                "score": vocab_score,
                "unique_words": unique_words,
                "total_content_words": content_words,
                "feedback": feedback,
                "richness_level": richness,
                "details": {
                    "type_token_ratio": round(ttr, 2),
                    "total_words": total_words,
                    "most_common_words": [{"word": w, "count": c} for w, c in most_common]
                }
            }
        
        except Exception as e:
            print(f"ERROR_VOCABULARY_ANALYSIS: {e}")
            return {
                "success": False,
                "score": 0,
                "unique_words": 0,
                "total_content_words": 0,
                "feedback": str(e),
                "richness_level": "Unknown",
                "details": {}
            }
