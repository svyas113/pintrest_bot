#!/bin/bash
# Start the FastAPI backend server

cd "$(dirname "$0")"

# Activate virtual environment
source venv/bin/activate

# Add current directory to PYTHONPATH so fastapi_fastworkflow can be imported as a module
export PYTHONPATH="$PWD:$PYTHONPATH"

# Start the server
python -m fastapi_fastworkflow \
  --workflow_path bakery_workflow \
  --env_file_path bakery_workflow/fastworkflow.env \
  --passwords_file_path bakery_workflow/fastworkflow.passwords.env \
  --startup_action bakery_workflow/startup_action.json \
  --port 8000 \
  --host 0.0.0.0

echo "Backend server stopped"
