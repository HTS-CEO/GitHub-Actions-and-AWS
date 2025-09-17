from typing import Any, Dict, List, Optional
import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Open Interpreter API", version="0.1.0")


class ChatMessage(BaseModel):
    role: str = Field(..., description="one of system|user|assistant")
    content: str


class ChatRequest(BaseModel):
    messages: List[ChatMessage]
    model: Optional[str] = None
    system: Optional[str] = None
    temperature: Optional[float] = 0.2


@app.get("/health")
def health() -> Dict[str, str]:
    return {"status": "ok"}


@app.post("/chat")
def chat(req: ChatRequest) -> Dict[str, Any]:
    model_name = req.model or os.getenv("OI_MODEL", "gpt-4o-mini")

    try:
        # Lazy import so the container can start without heavy init
        from interpreter import interpreter  # type: ignore
    except Exception as e:  # pragma: no cover
        raise HTTPException(status_code=500, detail=f"Failed to import Open Interpreter: {e}")

    # Configure interpreter
    if req.system:
        interpreter.system_message = req.system
    interpreter.model = model_name
    if req.temperature is not None:
        interpreter.temperature = req.temperature

    # Convert messages to a prompt; OI supports chat messages directly via .chat
    try:
        response = interpreter.chat([m.model_dump() for m in req.messages])
    except Exception as e:  # pragma: no cover
        raise HTTPException(status_code=500, detail=f"Open Interpreter error: {e}")

    # Basic normalization
    text = None
    if isinstance(response, dict) and "content" in response:
        text = response.get("content")
    elif isinstance(response, str):
        text = response

    return {"model": model_name, "response": text, "raw": response}

