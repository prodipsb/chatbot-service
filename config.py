import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DATABASE_URL = "sqlite:///./chatbot_service.db"
    SECRET_KEY = "your-secret-key-here"  # Change in production!
    ALGORITHM = "HS256"
    
settings = Settings()