from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles 
from sqlalchemy.orm import Session
from typing import Optional, List
import json

from app.database import get_db, init_db
from app.models import Client, FAQ, Conversation
from app.chatbot import chatbot
from app.models import Base

app = FastAPI(title="Chatbot Service API", version="1.0.0")

# Serve static files (widget.js, CSS, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")


# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()

# Dependency to verify API key
def get_client(api_key: str = Header(..., alias="X-API-Key"), db: Session = Depends(get_db)):
    client = db.query(Client).filter(Client.api_key == api_key, Client.is_active == True).first()
    if not client:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return client

# Pydantic models for request/response
from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    response: str
    intent: str
    confidence: float
    status: str
    session_id: str

class FAQCreate(BaseModel):
    question: str
    answer: str
    intent: str

# API Routes
@app.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    client: Client = Depends(get_client),
    db: Session = Depends(get_db)
):
    """Main chat endpoint"""
    try:
        # Get client's FAQs
        faqs = db.query(FAQ).filter(FAQ.client_id == client.id).all()
        faq_data = [
            {"question": faq.question, "answer": faq.answer, "intent": faq.intent}
            for faq in faqs
        ]
        
        # Get AI response
        result = chatbot.get_response(request.message, faq_data)
        
        # Save conversation
        conversation = Conversation(
            client_id=client.id,
            session_id=request.session_id,
            user_message=request.message,
            bot_response=result["response"],
            intent_detected=result["intent"],
            confidence=int(result["confidence"] * 100)
        )
        db.add(conversation)
        db.commit()
        
        return ChatResponse(
            response=result["response"],
            intent=result["intent"],
            confidence=result["confidence"],
            status=result["status"],
            session_id=request.session_id
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/faqs")
async def get_faqs(
    client: Client = Depends(get_client),
    db: Session = Depends(get_db)
):
    """Get all FAQs for a client"""
    faqs = db.query(FAQ).filter(FAQ.client_id == client.id).all()
    return [
        {
            "id": faq.id,
            "question": faq.question,
            "answer": faq.answer,
            "intent": faq.intent
        }
        for faq in faqs
    ]

@app.post("/faqs")
async def create_faq(
    faq: FAQCreate,
    client: Client = Depends(get_client),
    db: Session = Depends(get_db)
):
    """Create a new FAQ"""
    db_faq = FAQ(
        client_id=client.id,
        question=faq.question,
        answer=faq.answer,
        intent=faq.intent
    )
    db.add(db_faq)
    db.commit()
    
    # Retrain chatbot with new data
    faqs = db.query(FAQ).filter(FAQ.client_id == client.id).all()
    faq_data = [
        {"question": f.question, "answer": f.answer, "intent": f.intent}
        for f in faqs
    ]
    chatbot.train(faq_data)
    
    return {"message": "FAQ created successfully", "id": db_faq.id}

@app.get("/health")
async def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)