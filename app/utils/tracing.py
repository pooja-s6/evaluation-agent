"""
Tracing utilities for LangSmith integration
"""
from functools import wraps
from typing import Any, Callable, Optional
import time
import json


def traced(name: Optional[str] = None, log_input: bool = True, log_output: bool = True):
    """
    Decorator to trace function execution
    
    Currently logs to console. Can be extended with LangSmith integration.
    
    Args:
        name: Name for the trace
        log_input: Whether to log input arguments
        log_output: Whether to log output
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            trace_name = name or func.__name__
            
            # Log function call
            if log_input:
                print(f"[TRACE] Starting: {trace_name}")
                if kwargs:
                    print(f"[TRACE] Input: {json.dumps(kwargs, default=str, indent=2)}")
            
            # Execute function and measure time
            start_time = time.time()
            try:
                result = func(*args, **kwargs)
                duration = time.time() - start_time
                
                # Log execution result
                if log_output:
                    print(f"[TRACE] Completed: {trace_name} (Duration: {duration:.3f}s)")
                
                return result
            
            except Exception as e:
                duration = time.time() - start_time
                print(f"[TRACE] Failed: {trace_name} (Duration: {duration:.3f}s)")
                print(f"[TRACE] Error: {str(e)}")
                raise
        
        return wrapper
    return decorator


class TraceContext:
    """Context manager for tracing blocks of code"""
    
    def __init__(self, name: str):
        """Initialize trace context"""
        self.name = name
        self.start_time = None
    
    def __enter__(self):
        """Enter context"""
        self.start_time = time.time()
        print(f"[TRACE] Starting: {self.name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit context"""
        duration = time.time() - self.start_time
        if exc_type:
            print(f"[TRACE] Failed: {self.name} (Duration: {duration:.3f}s)")
            print(f"[TRACE] Error: {str(exc_val)}")
        else:
            print(f"[TRACE] Completed: {self.name} (Duration: {duration:.3f}s)")


# Future: LangSmith integration
def init_langsmith(api_key: str, project_name: str):
    """
    Initialize LangSmith tracing
    
    Args:
        api_key: LangSmith API key
        project_name: Project name in LangSmith
    """
    try:
        from langsmith import Client
        client = Client(api_key=api_key)
        print(f"[LANGSMITH] Initialized with project: {project_name}")
        return client
    except ImportError:
        print("[LANGSMITH] LangSmith not installed. Install with: pip install langsmith")
        return None
