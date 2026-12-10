#!/bin/bash
# LingoLOL Quick Start Script for macOS/Linux
# Run with: bash start.sh

set -e

echo ""
echo "============================================"
echo "  🤪 LingoLOL - Quick Start"
echo "============================================"
echo ""

# Check Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found! Please install Python 3.9+ first"
    exit 1
fi
echo "✅ Python found ($(python3 --version))"

# Create virtual environment
if [ ! -d "venv" ]; then
    echo ""
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "✅ Virtual environment created"
fi

# Activate virtual environment
echo ""
echo "Activating virtual environment..."
source venv/bin/activate
echo "✅ Virtual environment activated"

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install --quiet -r requirements.txt
echo "✅ Dependencies installed"

# Check .env file
if [ ! -f ".env" ]; then
    echo ""
    echo "⚠️  .env file not found!"
    echo "Copying .env.example to .env..."
    cp .env.example .env
    echo ""
    echo "📝 Please edit .env and add your API keys:"
    echo "   - Groq: https://console.groq.com"
    echo "   - Gemini: https://ai.google.dev"
    echo ""
    echo "Once you've added your API key, run this script again:"
    echo "   bash start.sh"
    echo ""
    exit 0
fi

# Verify setup
echo ""
echo "Running setup check..."
python check_setup.py
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Setup check failed. Please fix the issues above."
    exit 1
fi

# Run the app
echo ""
echo "============================================"
echo "🚀 Starting LingoLOL..."
echo ""
echo "👉 Open your browser and go to:"
echo "   http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo "============================================"
echo ""

uvicorn main:app --reload
