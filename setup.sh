#!/bin/bash

# NeoStats Retail Competitor Scout - Setup Script
# This script sets up the environment and generates test data

echo "🚀 Setting up NeoStats Retail Competitor Scout..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment (optional but recommended)
read -p "Do you want to create a virtual environment? (y/n) " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "✅ Virtual environment activated"
    echo ""
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt
echo "✅ Dependencies installed"
echo ""

# Check for .env file
if [ ! -f .env ]; then
    echo "⚠️  No .env file found. Creating from template..."
    cp .env.example .env
    echo "📝 Please edit .env and add your GOOGLE_API_KEY"
    echo ""
fi

# Generate test data
echo "📄 Generating test product catalog..."
python3 scripts/generate_mock_data.py
echo ""

echo "✅ Setup complete!"
echo ""
echo "📖 Next steps:"
echo "   1. Edit .env and add your GOOGLE_API_KEY"
echo "   2. Run: streamlit run app.py"
echo ""
echo "🎉 Happy price scouting!"
