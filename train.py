#!/usr/bin/env python
"""Train the bakery workflow using FastWorkflow Python API."""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# Set paths
workflow_path = Path(__file__).parent / "bakery_workflow"
env_file = workflow_path / "fastworkflow.env"
passwords_file = workflow_path / "fastworkflow.passwords.env"

print(f"Training workflow at: {workflow_path}")
print(f"Using env file: {env_file}")
print(f"Using passwords file: {passwords_file}")

# Load environment variables
load_dotenv(env_file)
load_dotenv(passwords_file)

# Import FastWorkflow
try:
    import fastworkflow
    from fastworkflow.train.__main__ import train_workflow
except ImportError:
    print("❌ Error: fastworkflow not installed")
    print("Run: pip install fastworkflow")
    sys.exit(1)

# Initialize FastWorkflow with environment
env_vars = dict(os.environ)
fastworkflow.init(env_vars=env_vars)

# Train the workflow
print("\n🔧 Starting training...")
try:
    train_workflow(str(workflow_path))
    print("\n✅ Training complete!")
    print(f"Models saved to: {workflow_path}/___command_info/")
except Exception as e:
    print(f"\n❌ Training failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
