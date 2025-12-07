#!/bin/bash
# Quick Setup Script for Enabled Voice AI Agent

echo "╔════════════════════════════════════════╗"
echo "║  Enabled Voice AI Agent - Setup       ║"
echo "╚════════════════════════════════════════╝"
echo ""

# Check Python installation
if ! command -v python &> /dev/null; then
    echo "❌ Python is not installed. Please install Python 3.8+"
    exit 1
fi

echo "✅ Python found: $(python --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source venv/bin/activate 2>/dev/null || venv\Scripts\activate

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "📝 Setting up environment configuration..."

# Create .env file if not exists
if [ ! -f .env ]; then
    echo "Creating .env file..."
    cp .env.example .env
    echo "⚠️  Please edit .env file and add your GEMINI_API_KEY"
    echo "   Get your API key from: https://makersuite.google.com/app/apikey"
else
    echo "✅ .env file already exists"
fi

echo ""
echo "╔════════════════════════════════════════╗"
echo "║  Setup Complete!                      ║"
echo "╚════════════════════════════════════════╝"
echo ""
echo "🚀 Quick Start:"
echo ""
echo "   Text Mode:"
echo "   python main.py"
echo ""
echo "   Voice Mode:"
echo "   python main.py --mode voice"
echo ""
echo "   Process Audio File:"
echo "   python main.py --file audio.wav --output response.txt"
echo ""
echo "📖 For more information, see README.md"
echo ""
