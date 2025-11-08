AI Chatbot Service
A fully-featured, multi-tenant AI chatbot service that can be embedded on any website. Provides intelligent responses using AI intent recognition and can be easily integrated with just a few lines of code.

Features
AI-Powered Responses: Uses TF-IDF and cosine similarity for intelligent intent recognition

Multi-Tenant Architecture: Serve multiple clients with complete data isolation

Easy Integration: Simple JavaScript widget for quick website embedding

Conversation History: Track all user interactions and bot responses

FAQ Management: Web dashboard to manage questions and answers

RESTful API: Complete API for customization and integration

Real-time Chat: WebSocket-based real-time communication

Technology Stack
Backend: Python with FastAPI

AI/ML: Scikit-learn, NLTK for natural language processing

Database: SQLite with SQLAlchemy ORM

Frontend: Vanilla JavaScript widget

Authentication: API Key-based authentication

Installation
Prerequisites
Python 3.8+

pip package manager

Step 1: Clone and Setup
bash
# Create project directory
mkdir chatbot-service
cd chatbot-service

# Create the project structure
mkdir -p app static
Step 2: Create Required Files
Copy all the files from the implementation:

requirements.txt

config.py

app/__init__.py

app/main.py

app/chatbot.py

app/models.py

app/database.py

static/widget.js

Step 3: Install Dependencies
bash
pip install -r requirements.txt
Step 4: Initialize Database
The database will be automatically initialized when you first run the application.

Quick Start
Running the Server
bash
python -m app.main
The server will start at http://localhost:8000

Testing the API
bash
# Test the chat endpoint
curl -X POST "http://localhost:8000/chat" \
     -H "Content-Type: application/json" \
     -H "X-API-Key: sample-key-123" \
     -d '{"message": "What are your business hours?", "session_id": "test123"}'
Expected Response
json
{
  "response": "We're open Monday to Friday, 9 AM to 6 PM EST.",
  "intent": "hours",
  "confidence": 1.0,
  "status": "success",
  "session_id": "test123"
}
Embedding on Websites
Method 1: JavaScript Widget (Recommended)
Add this code to your website's HTML:

html
<!DOCTYPE html>
<html>
<head>
    <title>My Website with Chatbot</title>
</head>
<body>
    <h1>Welcome to My Website</h1>
    <p>We have AI-powered customer support!</p>
    
    <!-- Chatbot Widget -->
    <script src="http://localhost:8000/static/widget.js"></script>
    <script>
        initChatbot({
            clientId: 'your-client-id',
            apiKey: 'your-api-key',
            apiUrl: 'http://localhost:8000'
        });
    </script>
</body>
</html>
Method 2: Direct API Integration
Use the REST API directly in your application:

javascript
const response = await fetch('http://localhost:8000/chat', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'X-API-Key': 'your-api-key'
    },
    body: JSON.stringify({
        message: 'User message here',
        session_id: 'unique-session-id'
    })
});
API Endpoints
Chat Endpoints
POST /chat - Send a message and get AI response

POST /chat-enhanced - Enhanced chat with GPT capabilities

Management Endpoints
GET /faqs - Get all FAQs for a client

POST /faqs - Create a new FAQ

POST /upload-pdf - Upload and train on PDF documents

System Endpoints
GET /health - Health check

GET /static/widget.js - JavaScript widget file

Configuration
Environment Variables
Create a .env file for configuration:

text
DATABASE_URL=sqlite:///./chatbot_service.db
SECRET_KEY=your-secret-key
OPENAI_API_KEY=your-openai-key  # For GPT features
Client Setup
The system comes with a sample client:

API Key: sample-key-123

Client ID: Auto-generated UUID

Sample FAQs Included
The system comes pre-loaded with sample FAQs:

Question	Intent	Answer
What are your business hours?	hours	We're open Monday to Friday, 9 AM to 6 PM EST.
Where are you located?	location	Our office is at 123 Main Street, but we serve customers worldwide online.
How can I contact support?	contact	You can email us at support@example.com or use this chat widget!
What is your return policy?	returns	We offer a 30-day money-back guarantee on all products.
Do you offer discounts?	discounts	Yes! We have seasonal promotions. Check our website for current offers.
How It Works
AI Processing Pipeline
Text Preprocessing: Clean and normalize user input

Intent Recognition: TF-IDF vectorization + cosine similarity

Confidence Scoring: Measure match quality (0.0 to 1.0)

Response Selection: Return appropriate answer based on confidence

Conversation Logging: Store all interactions for analytics

Multi-Tenant Security
Each client has a unique API key

Data is completely isolated between clients

All API requests are authenticated

Conversation history is client-specific

Deployment
Production Considerations
Database: Switch to PostgreSQL or MySQL

Security: Use proper SSL certificates

Scaling: Add load balancing for multiple instances

Monitoring: Add logging and performance monitoring

Backups: Implement regular database backups

Example Production Deployment
bash
# Using uvicorn with multiple workers
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4

# Or using gunicorn with uvicorn workers
gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app
Monitoring and Analytics
The system automatically tracks:

Conversation history

User questions and bot responses

Intent detection accuracy

Confidence scores

Session durations

Extending the System
Adding New Features
Human Handoff: Integrate with live chat services

Sentiment Analysis: Add emotion detection

Multi-language: Support multiple languages

Voice Interface: Add speech-to-text capabilities

Analytics Dashboard: Advanced reporting and insights

Custom AI Models
You can replace the TF-IDF model with:

Transformer models (BERT, etc.)

OpenAI GPT integration

Custom neural networks

Third-party NLP services

Troubleshooting
Common Issues
Module not found errors

bash
pip install -r requirements.txt
Database errors

bash
# Delete the database file and restart
rm chatbot_service.db
Widget not loading

Check if static files are being served

Verify CORS settings

Check browser console for errors

Getting Help
Check the logs for detailed error information:

bash
# Run with detailed logging
python -m app.main --log-level debug
License
This project is licensed under the MIT License - see the LICENSE file for details.

Contributing
We welcome contributions! Please feel free to submit pull requests, report bugs, and suggest new features.