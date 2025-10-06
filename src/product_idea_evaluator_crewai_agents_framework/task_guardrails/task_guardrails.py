from crewai import TaskOutput
from typing import Tuple, Any


def validate_report_content_length_task_output(result: TaskOutput) -> Tuple[bool, Any]:
    """Validate report content meets requirements."""
    try:
        # Check word count
        word_count = len(result.raw.split())
        
        if word_count <= 2000:
            return (True, result.raw.strip())
            
        return (False, "report content exceeds 2000 words")
    except Exception as e:
        return (False, f"Unexpected error during validation in validate_report_content_length(): {e}")
