class ChatbotWidget {
    constructor(options) {
        this.clientId = options.clientId;
        this.apiKey = options.apiKey;
        this.apiUrl = options.apiUrl || 'http://localhost:8000';
        this.sessionId = this.generateSessionId();
        this.isOpen = false;
        this.init();
    }

    generateSessionId() {
        return 'session_' + Math.random().toString(36).substr(2, 9);
    }

    init() {
        this.createWidget();
        this.loadCSS();
    }

    createWidget() {
        // Create container
        this.container = document.createElement('div');
        this.container.id = 'chatbot-widget';
        this.container.innerHTML = `
            <div class="chatbot-button" onclick="widget.toggleChat()">
                💬
            </div>
            <div class="chatbot-window">
                <div class="chatbot-header">
                    <h3>AI Assistant</h3>
                    <button class="close-btn" onclick="widget.toggleChat()">×</button>
                </div>
                <div class="chatbot-messages"></div>
                <div class="chatbot-input">
                    <input type="text" placeholder="Type your message..." />
                    <button onclick="widget.sendMessage()">Send</button>
                </div>
            </div>
        `;
        document.body.appendChild(this.container);
        
        // Store reference for global access
        window.widget = this;
        
        // Add enter key support
        this.input = this.container.querySelector('input');
        this.input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });
    }

    loadCSS() {
        const css = `
            #chatbot-widget {
                position: fixed;
                bottom: 20px;
                right: 20px;
                z-index: 10000;
                font-family: Arial, sans-serif;
            }

            .chatbot-button {
                width: 60px;
                height: 60px;
                background: #007bff;
                border-radius: 50%;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 24px;
                cursor: pointer;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                transition: transform 0.2s;
            }

            .chatbot-button:hover {
                transform: scale(1.1);
            }

            .chatbot-window {
                position: absolute;
                bottom: 70px;
                right: 0;
                width: 350px;
                height: 500px;
                background: white;
                border-radius: 10px;
                box-shadow: 0 5px 25px rgba(0,0,0,0.2);
                display: none;
                flex-direction: column;
            }

            .chatbot-window.open {
                display: flex;
            }

            .chatbot-header {
                background: #007bff;
                color: white;
                padding: 15px;
                border-radius: 10px 10px 0 0;
                display: flex;
                justify-content: between;
                align-items: center;
            }

            .chatbot-header h3 {
                margin: 0;
                flex: 1;
            }

            .close-btn {
                background: none;
                border: none;
                color: white;
                font-size: 20px;
                cursor: pointer;
            }

            .chatbot-messages {
                flex: 1;
                padding: 15px;
                overflow-y: auto;
                display: flex;
                flex-direction: column;
                gap: 10px;
            }

            .message {
                padding: 10px 15px;
                border-radius: 18px;
                max-width: 80%;
                word-wrap: break-word;
            }

            .user-message {
                background: #007bff;
                color: white;
                align-self: flex-end;
            }

            .bot-message {
                background: #f1f1f1;
                color: #333;
                align-self: flex-start;
            }

            .chatbot-input {
                padding: 15px;
                border-top: 1px solid #eee;
                display: flex;
                gap: 10px;
            }

            .chatbot-input input {
                flex: 1;
                padding: 10px;
                border: 1px solid #ddd;
                border-radius: 20px;
                outline: none;
            }

            .chatbot-input button {
                background: #007bff;
                color: white;
                border: none;
                padding: 10px 20px;
                border-radius: 20px;
                cursor: pointer;
            }
        `;
        
        const style = document.createElement('style');
        style.textContent = css;
        document.head.appendChild(style);
    }

    toggleChat() {
        this.isOpen = !this.isOpen;
        const window = this.container.querySelector('.chatbot-window');
        window.classList.toggle('open', this.isOpen);
        
        if (this.isOpen) {
            this.input.focus();
            this.addMessage('bot', 'Hello! How can I help you today?');
        }
    }

    addMessage(sender, text) {
        const messagesContainer = this.container.querySelector('.chatbot-messages');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        messageDiv.textContent = text;
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    async sendMessage() {
        const message = this.input.value.trim();
        if (!message) return;

        // Add user message
        this.addMessage('user', message);
        this.input.value = '';

        try {
            const response = await fetch(`${this.apiUrl}/chat`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-API-Key': this.apiKey
                },
                body: JSON.stringify({
                    message: message,
                    session_id: this.sessionId
                })
            });

            const data = await response.json();
            this.addMessage('bot', data.response);
        } catch (error) {
            this.addMessage('bot', 'Sorry, I encountered an error. Please try again.');
        }
    }
}

// Initialize widget when script loads
function initChatbot(config) {
    new ChatbotWidget(config);
}