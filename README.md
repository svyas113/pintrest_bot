# 🎂 Bakery Cake Recommendation System

An AI-powered agent that automates Pinterest cake searches for bakery customers. Built with FastWorkflow + FastAPI + PinScrape.

![Demo](demo.gif)

## Overview

This system automates the manual process of searching Pinterest for cake designs. Customers describe their requirements in natural language, and the AI agent:

1. ✅ Captures requirements (occasion, flavor, design style)
2. 🔍 Searches Pinterest automatically using pinscrape
3. 🖼️ Presents image options in a beautiful web interface
4. ⭐ Tracks customer selections

## Architecture

```
┌─────────────────┐
│  Frontend Web   │ (HTML/CSS/JS)
│   Chat UI       │
└────────┬────────┘
         │ HTTP/JSON
┌────────┴────────┐
│   FastAPI       │ (Port 8000)
│   Service       │ JWT Auth, Sessions
└────────┬────────┘
         │
┌────────┴────────┐
│  FastWorkflow   │ (AI Agent)
│   Agent         │ BakeryManager → Customer
└────────┬────────┘
         │
┌────────┴────────┐
│   PinScrape     │ → Pinterest
└─────────────────┘
```

## Components

### 1. FastWorkflow Agent ([bakery_workflow/](bakery_workflow/))
- **Application Logic:** BakeryManager (root context) + Customer (child context)
- **Commands:** Natural language interface for all operations
- **Context Navigation:** Hierarchical state management

### 2. FastAPI Service ([fastapi_fastworkflow/](fastapi_fastworkflow/))
- **Authentication:** JWT tokens (access + refresh)
- **Session Management:** Per-channel runtime state
- **Persistence:** Conversation store (Rdict-backed)
- **Endpoints:** `/initialize`, `/invoke_agent`, `/invoke_agent_stream`, etc.

### 3. Frontend ([frontend/](frontend/))
- **Chat Interface:** Real-time conversation with agent
- **Image Gallery:** Pinterest results display
- **Selection UI:** Click-to-select design

## Installation

### Prerequisites
- Python 3.11+
- Mistral AI API key (free tier available)

### Setup

1. **Clone and enter directory:**
```bash
cd /home/shivam/pintrest_bot
```

2. **Create virtual environment and install dependencies:**
```bash
python -m venv venv
source venv/bin/activate
pip install pinscrape fastworkflow
```

3. **Configure API keys:**
```bash
nano bakery_workflow/fastworkflow.passwords.env
```
Replace `your-mistral-api-key` with your actual API key from [Mistral AI](https://console.mistral.ai/)

4. **Train the workflow:**
```bash
source venv/bin/activate
fastworkflow train \
  bakery_workflow/ \
  bakery_workflow/fastworkflow.env \
  bakery_workflow/fastworkflow.passwords.env
```

## Usage

### Start the Backend

```bash
cd fastapi_fastworkflow
source ../venv/bin/activate

python -m fastapi_fastworkflow \
  --workflow_path ../bakery_workflow \
  --env_file_path ../bakery_workflow/fastworkflow.env \
  --passwords_file_path ../bakery_workflow/fastworkflow.passwords.env \
  --startup_action ../bakery_workflow/startup_action.json \
  --port 8000
```

### Start the Frontend

```bash
cd frontend
python -m http.server 3000
```

Then open: **http://localhost:3000**

### Example Conversation

```
You: Create a customer profile for Alice
Agent: ✅ Customer profile created for Alice

You: I need a chocolate transformer cake for a kid's birthday
Agent: ✅ Requirements saved: birthday chocolate transformer cake

You: Search Pinterest for matching cakes
Agent: ✨ Found 10 cake designs for: birthday chocolate transformer cake
[Images appear in gallery]

You: [Click on image #3]
Agent: ✅ Design 3 selected successfully!
```

## API Usage

### Initialize Session
```bash
curl -X POST http://localhost:8000/initialize \
  -H "Content-Type: application/json" \
  -d '{"channel_id": "customer_123", "user_id": "user@bakery.com"}'
```

### Send Message
```bash
curl -X POST http://localhost:8000/invoke_agent \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{"user_query": "I need a chocolate cake for a birthday"}'
```

### API Documentation
Once the server is running, visit: **http://localhost:8000/docs**

## Project Structure

```
pintrest_bot/
├── bakery_workflow/                # FastWorkflow agent
│   ├── application/                # Business logic
│   │   ├── bakery_manager.py       # Root context
│   │   └── customer.py             # Customer journey
│   ├── _commands/                  # Command definitions
│   │   ├── set_root_context.py    # Initialize system
│   │   ├── BakeryManager/          # Root context commands
│   │   │   ├── _BakeryManager.py   # Context navigation
│   │   │   ├── create_customer.py  # Create customer
│   │   │   └── list_customers.py   # List customers
│   │   └── Customer/               # Customer context commands
│   │       ├── _Customer.py        # Context navigation
│   │       ├── submit_requirements.py
│   │       ├── search_cakes.py     # Pinterest search
│   │       ├── view_results.py
│   │       └── select_design.py
│   ├── context_inheritance_model.json
│   ├── startup_action.json
│   ├── fastworkflow.env
│   └── fastworkflow.passwords.env
├── fastapi_fastworkflow/           # FastAPI service
│   ├── __main__.py                 # Main server
│   ├── utils.py                    # Session manager
│   ├── conversation_store.py       # Persistence
│   └── jwt_manager.py              # Auth
├── frontend/                       # Web interface
│   ├── index.html
│   ├── style.css
│   ├── app.js
│   └── README.md
├── bakery_data/                    # Conversation persistence
├── pinterest_cache/                # Temp image cache
└── venv/                           # Python virtual environment
```

## Features

### AI Agent Features
- ✅ Natural language understanding
- ✅ Context-aware conversations
- ✅ State management (requirements → search → selection)
- ✅ Input validation with error messages
- ✅ Conversation history persistence

### Pinterest Integration
- ✅ Automatic query building from requirements
- ✅ Configurable result count (default 10, max 50)
- ✅ Error handling (network errors, empty results)
- ✅ Session-scoped caching

### API Features
- ✅ JWT authentication
- ✅ Per-channel sessions
- ✅ Conversation persistence (Rdict)
- ✅ Streaming responses (NDJSON/SSE)
- ✅ OpenAPI/Swagger documentation

### Frontend Features
- ✅ Modern, responsive chat UI
- ✅ Pinterest image gallery
- ✅ Click-to-select images
- ✅ Real-time updates
- ✅ Mobile-friendly

## Testing

### CLI Testing
```bash
source venv/bin/activate
fastworkflow run \
  bakery_workflow/ \
  bakery_workflow/fastworkflow.env \
  bakery_workflow/fastworkflow.passwords.env \
  --startup_action bakery_workflow/startup_action.json

# Interactive session:
User > create customer Alice
User > I need a chocolate transformer cake for a birthday
User > search pinterest
User > select design 2
```

### API Testing
Use Swagger UI: http://localhost:8000/docs

## Troubleshooting

### "PinScrape not installed"
```bash
source venv/bin/activate
pip install pinscrape
```

### "Connection failed" in frontend
- Ensure FastAPI server is running on port 8000
- Check CORS settings

### "Mistral API error"
- Verify API key in `fastworkflow.passwords.env`
- Check API quota at https://console.mistral.ai/

### Pinterest images not loading
- Pinterest may block direct image URLs
- Try using a different search query

## Configuration

### Change Result Count
Edit `bakery_workflow/_commands/Customer/search_cakes.py`:
```python
max_results: int = Field(default=20, ge=1, le=50)
```

### Change API Endpoint
Edit `frontend/app.js`:
```javascript
const API_BASE_URL = 'http://your-server:8000';
```

### Change LLM Model
Edit `bakery_workflow/fastworkflow.env`:
```env
LLM_AGENT=openrouter/gpt-oss-20b:free  # Use free alternative
```

## Future Enhancements

- [ ] AI-powered image filtering (vision models)
- [ ] Selection feedback loop (ML-based ranking)
- [ ] Multi-modal search (upload reference image)
- [ ] Order system integration
- [ ] Mobile app version
- [ ] Social sharing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - See LICENSE file for details

## Acknowledgments

- **FastWorkflow** - Agent framework
- **PinScrape** - Pinterest image scraping
- **Mistral AI** - LLM models
- **FastAPI** - Web framework

## Support

For issues or questions:
- Check the [plan document](.claude/plans/iterative-stirring-wigderson.md)
- Review FastWorkflow documentation
- Open an issue on GitHub

## Secrets

This repository does not contain real API keys. To set up secrets locally, copy the example passwords file and fill in your keys:

```bash
cp bakery_workflow/fastworkflow.passwords.env.example bakery_workflow/fastworkflow.passwords.env
# edit bakery_workflow/fastworkflow.passwords.env and replace placeholders with your API keys
```

- Do **not** commit `bakery_workflow/fastworkflow.passwords.env`. It is listed in `.gitignore`.
- If you previously pushed secrets, rotate those credentials immediately.
- For CI/deployments, store secrets in your platform's secret manager (for GitHub: Repository Settings → Secrets).

---

Built with ❤️ for bakeries everywhere
