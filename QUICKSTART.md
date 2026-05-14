# 🚀 Quick Start Guide

Get your bakery agent running in 5 minutes!

## Step 1: Get Mistral API Key (1 minute)

1. Go to https://console.mistral.ai/
2. Sign up (free tier available)
3. Create an API key
4. Copy the key (starts with `sk-...`)

## Step 2: Configure API Key (30 seconds)

```bash
cd /home/shivam/pintrest_bot
nano bakery_workflow/fastworkflow.passwords.env
```

Replace ALL instances of `your-mistral-api-key` with your actual key:
```env
LITELLM_API_KEY_SYNDATA_GEN=sk-YOUR-KEY-HERE
LITELLM_API_KEY_PARAM_EXTRACTION=sk-YOUR-KEY-HERE
LITELLM_API_KEY_RESPONSE_GEN=sk-YOUR-KEY-HERE
LITELLM_API_KEY_PLANNER=sk-YOUR-KEY-HERE
LITELLM_API_KEY_AGENT=sk-YOUR-KEY-HERE
LITELLM_API_KEY_CONVERSATION_STORE=sk-YOUR-KEY-HERE
```

Save and exit (`Ctrl+O`, `Enter`, `Ctrl+X`)

## Step 3: Verify Dependencies (30 seconds)

```bash
cd /home/shivam/pintrest_bot
source venv/bin/activate
python -c "import pinscrape, fastworkflow; print('✅ All dependencies installed!')"
```

If this fails, run:
```bash
pip install pinscrape fastworkflow
```

## Step 4: Train the Workflow (2 minutes)

```bash
source venv/bin/activate
fastworkflow train \
  bakery_workflow/ \
  bakery_workflow/fastworkflow.env \
  bakery_workflow/fastworkflow.passwords.env
```

You should see:
```
✅ Training complete!
Models saved to bakery_workflow/___command_info/
```

## Step 5: Start the Backend (1 minute)

Open a terminal and run:
```bash
cd /home/shivam/pintrest_bot
./start_backend.sh
```

Wait for:
```
INFO: Uvicorn running on http://0.0.0.0:8000
```

## Step 6: Start the Frontend (30 seconds)

Open a NEW terminal and run:
```bash
cd /home/shivam/pintrest_bot
./start_frontend.sh
```

Wait for:
```
Starting frontend server on http://localhost:3000
```

## Step 7: Use the Agent! 🎉

1. Open your browser: **http://localhost:3000**
2. You should see the chat interface
3. Try these commands:

```
You: Create a customer profile for Alice
Agent: Customer profile created for Alice

You: I need a chocolate transformer cake for a birthday party
Agent: Requirements saved: birthday chocolate transformer cake

You: Search Pinterest for matching cakes
Agent: Found 10 cake designs!
[Images appear below]

You: [Click on image #3]
Agent: Design 3 selected successfully!
```

## Troubleshooting

### Problem: "PinScrape not installed"
**Solution:**
```bash
source venv/bin/activate
pip install pinscrape
```

### Problem: "Connection failed" in browser
**Solution:**
- Make sure backend is running (Step 5)
- Check http://localhost:8000/docs to confirm
- Look for errors in terminal where backend is running

### Problem: "Mistral API error"
**Solution:**
- Double-check API key in `bakery_workflow/fastworkflow.passwords.env`
- Verify key is active at https://console.mistral.ai/
- Check your API quota hasn't been exceeded

### Problem: Training fails
**Solution:**
```bash
# Check Python version (needs 3.11+)
python --version

# Reinstall FastWorkflow
pip install --upgrade fastworkflow

# Try training again
fastworkflow train bakery_workflow/ bakery_workflow/fastworkflow.env bakery_workflow/fastworkflow.passwords.env
```

### Problem: Images not loading
**Solution:**
- Pinterest may block some image URLs
- Try a different search query
- Check browser console for errors (F12)

## Next Steps

Once everything works:

1. **Test different queries:**
   - "I need a wedding cake with vanilla flavor and elegant design"
   - "Show me birthday cake options with princess theme"
   - "Find me chocolate cake designs for anniversary"

2. **Explore API documentation:**
   - Visit http://localhost:8000/docs
   - Try the interactive Swagger UI

3. **Customize settings:**
   - Change result count: Edit `bakery_workflow/_commands/Customer/search_cakes.py`
   - Change colors: Edit `frontend/style.css`
   - Change LLM model: Edit `bakery_workflow/fastworkflow.env`

4. **Read the full documentation:**
   - Main README: [README.md](README.md)
   - Frontend README: [frontend/README.md](frontend/README.md)
   - Implementation plan: [.claude/plans/iterative-stirring-wigderson.md](.claude/plans/iterative-stirring-wigderson.md)

## Need Help?

- Check the [main README](README.md) for detailed documentation
- Review the [implementation plan](.claude/plans/iterative-stirring-wigderson.md)
- Check FastWorkflow docs: https://github.com/radiantlogicinc/fastworkflow

---

**Congratulations!** 🎉 Your bakery agent is now running!
