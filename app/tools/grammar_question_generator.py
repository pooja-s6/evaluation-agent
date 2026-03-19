"""
Grammar Question Generator Tool
Generates grammar MCQ questions based on topic and difficulty
"""
from pydantic import BaseModel
from typing import Dict, Literal, List, Optional
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
import json

load_dotenv()


class GrammarMCQ(BaseModel):
    """Grammar MCQ question model"""
    topic: str
    difficulty: str
    passage: Optional[str] = None
    question: str
    options: Dict[Literal["a", "b", "c", "d"], str]
    correct_answer: Literal["a", "b", "c", "d"]
    explanation: str


class GrammarMCQListOutput(BaseModel):
    """List of grammar MCQ questions"""
    questions: List[GrammarMCQ]


GRAMMAR_PROMPT_TEMPLATE = """Generate {count} grammar MCQ questions.

Topic: {topic}
Difficulty: {difficulty}

Return STRICT JSON with this structure:

{
  "questions": [
    {
      "topic": "{topic}",
      "difficulty": "{difficulty}",
      "passage": null,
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
- Exactly 4 options.
- Only one correct answer.
- Avoid duplicate questions.
- Avoid options like "All of the above" or "None of the above".
- Ensure difficulty matches the requested level.
- Output must be valid JSON only.
"""


def generate_grammar_mcqs(topic: str, difficulty: str, count: int = 5) -> str:
    """
    Generate grammar MCQ questions
    
    Args:
        topic: Grammar topic
        difficulty: Difficulty level (beginner, intermediate, advanced)
        count: Number of questions to generate
        
    Returns:
        JSON string with generated questions
    """
    print(f"TOOL: Generating {count} {difficulty} grammar MCQs for topic: {topic}")
    
    max_tokens = int(os.getenv("MAX_TOKENS_FROM_TOOLS", 1500))
    llm = ChatOpenAI(model="gpt-4o-mini", max_tokens=max_tokens, temperature=0.5)
    structured_llm = llm.with_structured_output(GrammarMCQListOutput, method="function_calling")
    
    prompt = (
        GRAMMAR_PROMPT_TEMPLATE
        .replace("{topic}", topic)
        .replace("{difficulty}", difficulty)
        .replace("{count}", str(count))
    )
    
    result: GrammarMCQListOutput = structured_llm.invoke(prompt)
    return result.model_dump_json()
