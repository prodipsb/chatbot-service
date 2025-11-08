from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.models import Base
from config import settings

engine = create_engine(settings.DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def init_db():
    Base.metadata.create_all(bind=engine)
    
    # Create a sample client
    db = SessionLocal()
    try:
        from app.models import Client
        sample_client = db.query(Client).filter(Client.name == "Sample Client").first()
        if not sample_client:
            sample_client = Client(
                name="Sample Client",
                website="https://example.com",
                api_key="sample-key-123"
            )
            db.add(sample_client)
            db.commit()
            
            # Add sample FAQs
            from app.models import FAQ
            sample_faqs = [
                {"question": "What are your business hours?", "answer": "We're open Monday to Friday, 9 AM to 6 PM EST.", "intent": "hours"},
                {"question": "Where are you located?", "answer": "Our office is at 123 Main Street, but we serve customers worldwide online.", "intent": "location"},
                {"question": "How can I contact support?", "answer": "You can email us at support@example.com or use this chat widget!", "intent": "contact"},
                {"question": "What is your return policy?", "answer": "We offer a 30-day money-back guarantee on all products.", "intent": "returns"},
                {"question": "Do you offer discounts?", "answer": "Yes! We have seasonal promotions. Check our website for current offers.", "intent": "discounts"}
            ]
            
            for faq in sample_faqs:
                db_faq = FAQ(
                    client_id=sample_client.id,
                    question=faq["question"],
                    answer=faq["answer"],
                    intent=faq["intent"]
                )
                db.add(db_faq)
            db.commit()
    finally:
        db.close()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()