"""
Chat route - Conversational Q&A with grounded evidence
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any
from datetime import datetime

from backend.services.chat_service import ChatService
from backend.utils.helpers import log_request, log_error

router = APIRouter(prefix="/chat", tags=["chat"])


class ChatRequest(BaseModel):
    """Chat request model."""
    question: str = Field(..., min_length=5, max_length=500, description="User question about content")


@router.post("")
async def chat(request: ChatRequest) -> Dict[str, Any]:
    """
    Chat endpoint for Q&A about content performance.
    
    Uses RAG (Retrieval Augmented Generation):
    1. Parse the question
    2. Search for relevant articles
    3. Gather supporting statistics
    4. Get historical trends
    5. Use Claude to provide grounded answers
    
    Example questions:
    - "What are the best performing tutorials for AI?"
    - "How is our beginner content performing?"
    - "What topics are emerging with growth?"
    - "Compare blog vs YouTube performance"
    """
    log_request("/chat", "POST", {"question": request.question})
    
    try:
        service = ChatService()
        response = service.retrieval_augmented_answer(request.question)
        
        return {
            'timestamp': datetime.now().isoformat(),
            'chat': response,
        }
    
    except Exception as e:
        log_error("/chat", e, f"Question: {request.question}")
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


@router.post("/health")
async def chat_health() -> Dict[str, str]:
    """Health check endpoint."""
    log_request("/chat/health", "POST")
    return {
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
    }
