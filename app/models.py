from pydantic import BaseModel, HttpUrl, Field
from typing import Optional, Any, Dict

class TaskRequest(BaseModel):
    email: str
    secret: str
    url: HttpUrl
    # Allow extra fields to be passed without error
    class Config:
        extra = "allow"

class TaskResult(BaseModel):
    correct: bool
    url: Optional[HttpUrl] = None
    reason: Optional[str] = None
