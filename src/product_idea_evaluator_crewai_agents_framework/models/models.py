from pydantic import BaseModel, Field
from typing import List, Optional

class Topic(BaseModel):
    name: str = Field(..., description="Section title, e.g., 'Market Analysis'")
    questions: List[str] = Field(default_factory=list, description="Bullet questions for this topic")

class PlanEvaluation(BaseModel):
    topics: List[Topic] = Field(default_factory=list, description="Ordered list of topics with questions")