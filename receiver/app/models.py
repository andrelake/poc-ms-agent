from typing import Any, Dict
from pydantic import BaseModel
from app.enums import Domain


class ProcessRequest(BaseModel):
    data: Dict[str, Any]
    prompt: str


class ProcessResponse(BaseModel):
    domain: Domain
    result: Dict[str, Any]
