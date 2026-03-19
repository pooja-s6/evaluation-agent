"""Admin Agent - Educational Content Generation Orchestrator

Purpose:
    Intelligent agent that orchestrates content generation tasks
    for educational administrators.

Architecture:
    Generation Request → Agent → AdminService → Tools → LLM

Supported Tasks:
    1. generate_grammar_questions - Create grammar MCQ exercises
    2. generate_passages - Generate comprehension passages

Key Responsibilities:
    1. Route task requests to appropriate service methods
    2. Validate and extract task parameters
    3. Orchestrate service-level generation
    4. Return formatted results

Agent Pattern:
    ✓ Task routing: Delegate to appropriate service method
    ✓ Parameter extraction: Parse kwargs for flexible API
    ✓ Service delegation: Clean separation of concerns
    ✓ Error handling: Graceful handling of unknown tasks
"""

from typing import Dict, Any
from app.services.admin_service import AdminService


class AdminAgent:
    """Agent orchestrating educational content generation tasks
    
    Coordinates grammar question generation and passage creation
    through the AdminService, providing a unified interface for
    content generation operations.
    """
    
    # ========================================================================
    # Initialization
    # ========================================================================
    
    def __init__(self):
        """Initialize the admin agent with AdminService
        
        Creates a new AdminService instance that handles the actual
        business logic for question and passage generation.
        """
        self.service = AdminService()
    
    # ========================================================================
    # Public Methods
    # ========================================================================
    
    def execute(self, task: str, **kwargs) -> Dict[str, Any]:
        """Execute admin generation tasks
        
        Routes task requests to appropriate service methods based on
        task type. Supports grammar question generation and passage
        generation with configurable parameters.
        
        Args:
            task (str): Type of task to execute:
                - "generate_grammar_questions": Create grammar MCQs
                - "generate_passages": Create comprehension passages
            **kwargs: Task-specific parameters:
                - count: Number of items to generate (1-100)
                - topic: Subject topic for generation
                - difficulty: Difficulty level (beginner|intermediate|advanced)
        
        Returns:
            Dict[str, Any]: Task execution result with structure:
                {
                    "success": bool,
                    "type": "grammar"|"passage",
                    "count": int,
                    "items": [...],
                    "error": "error message (if failed)"
                }
        
        Raises:
            Returns error dict if task is not recognized
        """
        print(f"AGENT: Executing admin task: {task} with params: {kwargs}")
        
        # ====================================================================
        # Task 1: Generate Grammar Questions
        # ====================================================================
        if task == "generate_grammar_questions":
            # Extract parameters with sensible defaults
            count = kwargs.get("count", 5)
            topic = kwargs.get("topic", "General Grammar")
            difficulty = kwargs.get("difficulty", "intermediate")
            
            print(f"AGENT: Routing to grammar question generation (count={count}, difficulty={difficulty})")
            
            # Delegate to service for actual generation
            result = self.service.generate_grammar_questions(count, topic, difficulty)
            return result
        
        # ====================================================================
        # Task 2: Generate Comprehension Passages
        # ====================================================================
        elif task == "generate_passages":
            # Extract parameters with sensible defaults
            count = kwargs.get("count", 3)
            topic = kwargs.get("topic", "General Knowledge")
            difficulty = kwargs.get("difficulty", "intermediate")
            
            print(f"AGENT: Routing to passage generation (count={count}, difficulty={difficulty})")
            
            # Delegate to service for actual generation
            result = self.service.generate_passages(count, topic, difficulty)
            return result
        
        # ====================================================================
        # Error: Unknown Task
        # ====================================================================
        else:
            error_msg = f"Unknown task: {task}"
            print(f"ERROR_ADMIN_AGENT: {error_msg}")
            return {
                "success": False,
                "error": error_msg
            }
