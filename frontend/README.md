# Bakery Cake Finder - Frontend

A beautiful web chat interface for the FastWorkflow bakery agent.

## Features

- 🎨 Modern, responsive chat UI
- 🖼️ Pinterest image gallery with selection
- 🔐 JWT authentication (automatic)
- 💬 Real-time conversation with AI agent
- 📱 Mobile-friendly design

## Setup

### 1. Start the FastAPI Backend

First, make sure the FastAPI server is running:

```bash
cd /home/shivam/pintrest_bot/fastapi_fastworkflow

# Activate virtual environment
source ../venv/bin/activate

# Start the server
python -m fastapi_fastworkflow \
  --workflow_path /home/shivam/pintrest_bot/bakery_workflow \
  --env_file_path /home/shivam/pintrest_bot/bakery_workflow/fastworkflow.env \
  --passwords_file_path /home/shivam/pintrest_bot/bakery_workflow/fastworkflow.passwords.env \
  --startup_action /home/shivam/pintrest_bot/bakery_workflow/startup_action.json \
  --port 8000
```

### 2. Open the Frontend

Since this is a static HTML/JS app, you can open it in several ways:

**Option A: Simple HTTP Server (Recommended)**
```bash
cd /home/shivam/pintrest_bot/frontend
python -m http.server 3000
```
Then open: http://localhost:3000

**Option B: Live Server (VS Code Extension)**
- Install "Live Server" extension in VS Code
- Right-click index.html → "Open with Live Server"

**Option C: Direct File Open**
- Open index.html directly in your browser
- Note: Some features may not work due to CORS restrictions

## Usage

1. **Initialize**: The app automatically connects to the FastAPI backend
2. **Create Customer**: Type "Create a customer profile for [Name]"
3. **Submit Requirements**: Say "I need a chocolate transformer cake for a birthday"
4. **Search**: Say "Search Pinterest for cakes"
5. **View Results**: Images will appear in the gallery below
6. **Select**: Click on an image or type "Select design [number]"

## Example Conversation

```
You: Create a customer profile for Alice
Agent: Customer profile created for Alice

You: I need a chocolate transformer cake for a birthday party
Agent: Requirements saved: birthday chocolate transformer cake

You: Search Pinterest for matching cakes
Agent: ✨ Found 10 cake designs for: birthday chocolate transformer cake
[Images appear in gallery]

You: [Click on image #3]
Agent: Design 3 selected successfully!
```

## Configuration

Edit `app.js` to change the API endpoint:

```javascript
const API_BASE_URL = 'http://localhost:8000';  // Change this if needed
```

## Troubleshooting

**"Connection failed"**
- Make sure the FastAPI server is running on port 8000
- Check CORS settings in the FastAPI server

**Images not loading**
- Pinterest may block direct image URLs
- Try using a proxy or caching service

**"Token expired"**
- The app automatically refreshes tokens
- If it fails, refresh the page to reconnect

## Architecture

```
Frontend (Port 3000)
    ↓ HTTP/JSON
FastAPI Backend (Port 8000)
    ↓
FastWorkflow Agent
    ↓
PinScrape → Pinterest
```

## Technologies

- **HTML5** - Structure
- **CSS3** - Styling with animations
- **Vanilla JavaScript** - No frameworks, fast and lightweight
- **Fetch API** - HTTP requests
- **LocalStorage** - Session management

## Future Enhancements

- [ ] Image caching for faster loads
- [ ] Multiple image selection
- [ ] Share designs via social media
- [ ] Save favorite designs
- [ ] Mobile app version
