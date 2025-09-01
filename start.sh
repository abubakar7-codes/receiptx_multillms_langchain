#!/bin/bash

echo "Starting Venther Workpad WhatsApp Agent..."
echo

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv .venv
fi

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Install/upgrade dependencies
echo "Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Start the application
echo
echo "Starting server on http://localhost:8000"
echo "Press Ctrl+C to stop"
echo
uvicorn app.main:app --reload --port 8000
