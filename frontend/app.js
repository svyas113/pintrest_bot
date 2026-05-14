// FastWorkflow Bakery Chat Application

const API_BASE_URL = 'http://localhost:8000';

class BakeryChat {
    constructor() {
        this.accessToken = null;
        this.refreshToken = null;
        this.channelId = `customer_${Date.now()}`;
        this.currentContext = 'Initializing...';
        this.searchResults = [];

        this.chatMessages = document.getElementById('chat-messages');
        this.userInput = document.getElementById('user-input');
        this.sendBtn = document.getElementById('send-btn');
        this.connectionStatus = document.getElementById('connection-status');
        this.contextStatus = document.getElementById('current-context');
        this.imageGallery = document.getElementById('image-gallery');
        this.galleryGrid = document.getElementById('gallery-grid');
        this.newConversationBtn = document.getElementById('new-conversation-btn');

        this.initEventListeners();
        this.initialize();
    }

    initEventListeners() {
        this.sendBtn.addEventListener('click', () => this.sendMessage());
        this.userInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                this.sendMessage();
            }
        });
        this.newConversationBtn.addEventListener('click', () => this.startNewConversation());
    }

    async initialize() {
        try {
            this.updateConnectionStatus('Connecting...', 'connecting');

            const response = await fetch(`${API_BASE_URL}/initialize`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    channel_id: this.channelId,
                    user_id: 'webapp_user'
                })
            });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            this.accessToken = data.access_token;
            this.refreshToken = data.refresh_token;

            // Display startup message if available
            if (data.startup_output && data.startup_output.command_responses) {
                const startupMsg = data.startup_output.command_responses[0].response;
                this.addMessage(startupMsg, 'agent');
            }

            this.updateConnectionStatus('Connected', 'connected');
            this.updateContext('BakeryManager');

            // Clear welcome message after initialization
            setTimeout(() => {
                const welcomeMsg = document.querySelector('.welcome-message');
                if (welcomeMsg) {
                    welcomeMsg.style.display = 'none';
                }
            }, 1000);

        } catch (error) {
            console.error('Initialization failed:', error);
            this.updateConnectionStatus('Connection failed', 'error');
            this.addMessage(`Failed to connect to server: ${error.message}. Make sure the FastAPI server is running on ${API_BASE_URL}`, 'agent');
        }
    }

    async sendMessage() {
        const query = this.userInput.value.trim();
        if (!query || !this.accessToken) return;

        // Add user message to chat
        this.addMessage(query, 'user');
        this.userInput.value = '';
        this.sendBtn.disabled = true;

        try {
            const response = await fetch(`${API_BASE_URL}/invoke_agent`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.accessToken}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_query: query,
                    timeout_seconds: 60
                })
            });

            if (!response.ok) {
                if (response.status === 401) {
                    // Token expired, try to refresh
                    await this.refreshAccessToken();
                    return this.sendMessage();
                }
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            this.handleCommandOutput(data);

        } catch (error) {
            console.error('Send message failed:', error);
            this.addMessage(`Error: ${error.message}`, 'agent');
        } finally {
            this.sendBtn.disabled = false;
        }
    }

    handleCommandOutput(output) {
        // Update context if available
        if (output.context) {
            this.updateContext(output.context);
        }

        // Display command responses
        if (output.command_responses) {
            output.command_responses.forEach(response => {
                if (response.response) {
                    // Try to parse JSON response
                    try {
                        const parsed = JSON.parse(response.response.replace('Response: ', ''));
                        this.handleStructuredResponse(parsed);
                    } catch (e) {
                        // Not JSON, display as text
                        this.addMessage(response.response, 'agent');
                    }
                }
            });
        }
    }

    async handleStructuredResponse(data) {
        // Handle different response types
        if (data.success && data.query && data.images) {
            // Search was successful, now fetch the images
            this.addMessage(`✨ ${data.message}`, 'agent');
            this.displaySearchResults(data.images);

        } else if (data.message) {
            // Generic message
            this.addMessage(data.message, 'agent');
        } else {
            // Fallback: display JSON
            this.addMessage(JSON.stringify(data, null, 2), 'agent');
        }
    }

    displaySearchResults(images) {
        this.searchResults = images;

        // Display images in gallery
        this.galleryGrid.innerHTML = '';
        this.imageGallery.style.display = 'block';

        this.searchResults.forEach((path, index) => {
            const item = document.createElement('div');
            item.className = 'gallery-item';
            item.onclick = () => this.selectImage(index);

            const imageUrl = `${API_BASE_URL}/static/${path}`;
            item.innerHTML = `
                <div class="gallery-item-index">${index}</div>
                <img src="${imageUrl}" alt="Cake design ${index}" onerror="this.src='data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 200 200%22%3E%3Crect fill=%22%23f3f4f6%22 width=%22200%22 height=%22200%22/%3E%3Ctext x=%2250%25%22 y=%2250%25%22 text-anchor=%22middle%22 dy=%22.3em%22 fill=%22%239ca3af%22 font-family=%22sans-serif%22%3EImage unavailable%3C/text%3E%3C/svg%3E'">
            `;

            this.galleryGrid.appendChild(item);
        });

        // Scroll gallery into view
        this.imageGallery.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }

    async selectImage(index) {
        // Visual feedback
        document.querySelectorAll('.gallery-item').forEach((item, i) => {
            item.classList.toggle('selected', i === index);
        });

        // Send selection command
        this.userInput.value = `Select design ${index}`;
        await this.sendMessage();
    }

    addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message message-${sender}`;

        const bubbleDiv = document.createElement('div');
        bubbleDiv.className = 'message-bubble';
        bubbleDiv.textContent = text;

        const metaDiv = document.createElement('div');
        metaDiv.className = 'message-metadata';
        metaDiv.textContent = new Date().toLocaleTimeString();

        messageDiv.appendChild(bubbleDiv);
        messageDiv.appendChild(metaDiv);

        this.chatMessages.appendChild(messageDiv);
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }

    updateConnectionStatus(text, status) {
        this.connectionStatus.textContent = text;
        this.connectionStatus.className = status;
    }

    updateContext(context) {
        this.currentContext = context;
        this.contextStatus.textContent = context;
    }

    async refreshAccessToken() {
        try {
            const response = await fetch(`${API_BASE_URL}/refresh_token`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.refreshToken}`
                }
            });

            if (!response.ok) {
                throw new Error('Token refresh failed');
            }

            const data = await response.json();
            this.accessToken = data.access_token;
            this.refreshToken = data.refresh_token;

        } catch (error) {
            console.error('Token refresh failed:', error);
            this.updateConnectionStatus('Session expired', 'error');
            this.addMessage('Session expired. Please refresh the page.', 'agent');
        }
    }

    async startNewConversation() {
        try {
            const response = await fetch(`${API_BASE_URL}/new_conversation`, {
                method: 'POST',
                headers: {
                    'Authorization': `Bearer ${this.accessToken}`,
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    channel_id: this.channelId
                })
            });

            if (response.ok) {
                // Clear chat
                this.chatMessages.innerHTML = '';
                this.galleryGrid.innerHTML = '';
                this.imageGallery.style.display = 'none';
                this.searchResults = [];

                this.addMessage('Started a new conversation. How can I help you today?', 'agent');
            }
        } catch (error) {
            console.error('New conversation failed:', error);
        }
    }
}

// Initialize the app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new BakeryChat();
});
