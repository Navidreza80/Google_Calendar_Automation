from pydantic import BaseModel
from typing import Optional


class PromptRequest(BaseModel):
    prompt: str
    access_token: str


class AgentResponse(BaseModel):
    text: str
    suggestion_type: Optional[str] = None
    confidence: Optional[float] = None