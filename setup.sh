#!/bin/bash
# Setup script for AI Evaluation Portfolio

echo "🚀 AI Evaluation Portfolio Setup"
echo "=================================="
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 not found. Please install Python 3.10 or higher."
    exit 1
fi

# Create virtual environment
echo ""
echo "Creating virtual environment..."
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo ""
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo ""
echo "Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo ""
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  IMPORTANT: Edit .env and add your Hugging Face API token!"
    echo "   Get your token from: https://huggingface.co/settings/tokens"
fi

echo ""
echo "=================================="
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Add your Hugging Face token to .env file:"
echo "   nano .env"
echo ""
echo "3. Test the scenario validator:"
echo "   cd scenario-validator && python validator.py test-scenarios.yaml"
echo ""
echo "4. Test API connection:"
echo "   cd llm-limitation-explorer && python test_connection.py"
echo ""
echo "5. Run hallucination tests:"
echo "   cd llm-limitation-explorer && python hallucination_tests.py"
echo ""