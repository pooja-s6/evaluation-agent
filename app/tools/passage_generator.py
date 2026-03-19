"""
Passage Generator Tool
Generates reading comprehension passages with MCQ questions
"""
from pydantic import BaseModel
from typing import Dict, Literal, List, Optional
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()


class ComprehensionQuestion(BaseModel):
    """Comprehension MCQ question model"""
    topic: str
    difficulty: str
    passage: str
    question: str
    options: Dict[Literal["a", "b", "c", "d"], str]
    correct_answer: Literal["a", "b", "c", "d"]
    explanation: str


class ComprehensionPassage(BaseModel):
    """Comprehension passages with questions"""
    questions: List[ComprehensionQuestion]


PASSAGE_PROMPT_TEMPLATE = """Generate one reading passage and {count} comprehension MCQ questions.

Topic: {topic}
Difficulty: {difficulty}

Return STRICT JSON with this structure:

{
  "questions": [
    {
      "topic": "{topic}",
      "difficulty": "{difficulty}",
      "passage": "string",
      "question": "string",
      "options": {
        "a": "string",
        "b": "string",
        "c": "string",
        "d": "string"
      },
      "correct_answer": "a|b|c|d",
      "explanation": "string"
    }
  ]
}

Rules:
- Create ONE passage.
- All questions must be based on the passage.
- The same passage must appear in every question object.
- Exactly 4 options per question.
- Avoid options like "All of the above" or "None of the above".
- Only one correct answer.
- Ensure questions match the requested difficulty.
- Output valid JSON only.
"""


def generate_comprehension_passages(topic: str, difficulty: str, count: int = 3) -> str:
    """
    Generate comprehension passages with questions
    
    Args:
        topic: Topic for passages
        difficulty: Difficulty level (beginner, intermediate, advanced)
        count: Number of questions to generate for passage
        
    Returns:
        JSON string with generated passages and questions
    """
    print(f"TOOL: Generating {count} {difficulty} comprehension passages for topic: {topic}")
    
    max_tokens = int(os.getenv("MAX_TOKENS_FROM_TOOLS", 1500))
    llm = ChatOpenAI(model="gpt-4o-mini", max_tokens=max_tokens, temperature=0.5)
    structured_llm = llm.with_structured_output(ComprehensionPassage, method="function_calling")
    
    prompt = (
        PASSAGE_PROMPT_TEMPLATE
        .replace("{topic}", topic)
        .replace("{difficulty}", difficulty)
        .replace("{count}", str(count))
    )
    
    result: ComprehensionPassage = structured_llm.invoke(prompt)
    return result.model_dump_json()
