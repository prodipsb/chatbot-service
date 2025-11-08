from sqlalchemy import Column, Integer, String, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
from datetime import datetime
import uuid

Base = declarative_base()

def generate_uuid():
    return str(uuid.uuid4())

class Client(Base):
    __tablename__ = "clients"
    
    id = Column(String, primary_key=True, default=generate_uuid)
    name = Column(String, nullable=False)
    website = Column(String)
    api_key = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    is_active = Column(Boolean, default=True)
    
    # Relationships
    conversations = relationship("Conversation", back_populates="client")
    faqs = relationship("FAQ", back_populates="client")

class FAQ(Base):
    __tablename__ = "faqs"
    
    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(String, ForeignKey("clients.id"))
    question = Column(String, nullable=False)
    answer = Column(Text, nullable=False)
    intent = Column(String)  # For AI classification
    
    client = relationship("Client", back_populates="faqs")

class Conversation(Base):
    __tablename__ = "conversations"
    
    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(String, ForeignKey("clients.id"))
    session_id = Column(String, nullable=False)
    user_message = Column(Text)
    bot_response = Column(Text)
    intent_detected = Column(String)
    confidence = Column(Integer)  # 0-100%
    created_at = Column(DateTime, default=datetime.utcnow)
    
    client = relationship("Client", back_populates="conversations")