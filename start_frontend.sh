#!/bin/bash
# Start the frontend web server

cd "$(dirname "$0")/frontend"

echo "Starting frontend server on http://localhost:3000"
echo "Press Ctrl+C to stop"

python -m http.server 3000
