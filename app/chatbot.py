import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.preprocessing import LabelEncoder
import nltk
import re
import json
from typing import Dict, List, Tuple
import logging

# Download required NLTK data
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

logger = logging.getLogger(__name__)

class AIChatbot:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words='english',
            ngram_range=(1, 2),
            max_features=1000
        )
        self.label_encoder = LabelEncoder()
        self.is_trained = False
        self.intents = []
        self.responses = {}
        
    def preprocess_text(self, text: str) -> str:
        """Clean and preprocess input text"""
        text = text.lower().strip()
        text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
        return text
    
    def train(self, faqs: List[Dict]):
        """Train the AI model on FAQ data"""
        if not faqs:
            logger.warning("No FAQs provided for training")
            return
            
        questions = []
        self.intents = []
        self.responses = {}
        
        for faq in faqs:
            processed_question = self.preprocess_text(faq['question'])
            questions.append(processed_question)
            self.intents.append(faq['intent'])
            self.responses[faq['intent']] = faq['answer']
        
        # Train TF-IDF vectorizer
        if questions:
            self.X = self.vectorizer.fit_transform(questions)
            self.y = self.label_encoder.fit_transform(self.intents)
            self.is_trained = True
            logger.info(f"Model trained on {len(questions)} FAQs")
    
    def predict_intent(self, message: str) -> Tuple[str, float]:
        """Predict the intent of a user message"""
        if not self.is_trained:
            return "fallback", 0.0
            
        processed_message = self.preprocess_text(message)
        message_vec = self.vectorizer.transform([processed_message])
        
        # Calculate similarity scores
        similarities = cosine_similarity(message_vec, self.X)
        max_similarity = np.max(similarities)
        best_match_idx = np.argmax(similarities)
        
        intent = self.intents[best_match_idx]
        confidence = float(max_similarity)
        
        return intent, confidence
    
    def get_response(self, message: str, client_faqs: List[Dict]) -> Dict:
        """Generate response for user message"""
        if not client_faqs:
            return {
                "response": "I'm still learning. Please contact support for assistance.",
                "intent": "no_data",
                "confidence": 0.0,
                "status": "no_data"
            }
        
        # Train or retrain if needed
        if not self.is_trained:
            self.train(client_faqs)
        
        intent, confidence = self.predict_intent(message)
        
        if confidence > 0.3:  # Confidence threshold
            response = self.responses.get(intent, "I'm not sure how to help with that.")
            status = "success"
        else:
            response = "I'm not sure I understand. Could you rephrase your question?"
            intent = "fallback"
            status = "low_confidence"
        
        return {
            "response": response,
            "intent": intent,
            "confidence": confidence,
            "status": status
        }

# Global chatbot instance
chatbot = AIChatbot()