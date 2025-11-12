#!/bin/bash
# Setup script for The Azure Ascent

echo "╔═══════════════════════════════════════════════════════════════╗"
echo "║                                                               ║"
echo "║           THE AZURE ASCENT: FRACTURED SKIES                   ║"
echo "║                      Setup Script                             ║"
echo "║                                                               ║"
echo "╚═══════════════════════════════════════════════════════════════╝"
echo ""

# Check Python version
echo "Checking Python version..."
python3 --version

if [ $? -ne 0 ]; then
    echo "❌ Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

# Install Python dependencies
echo ""
echo "Installing Python dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies."
    exit 1
fi

echo "✓ Python dependencies installed"

# Check for Ollama
echo ""
echo "Checking for Ollama (optional, for LLM integration)..."
if command -v ollama &> /dev/null; then
    echo "✓ Ollama found"
    echo ""
    echo "Recommended models for The Azure Ascent:"
    echo "  - ollama pull phi3       (1.3GB, fast, good quality)"
    echo "  - ollama pull mistral    (4GB, slower, better quality)"
    echo "  - ollama pull tinyllama  (600MB, fastest, lower quality)"
    echo ""
    read -p "Would you like to pull phi3 now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        ollama pull phi3
    fi
else
    echo "⚠ Ollama not found"
    echo ""
    echo "Ollama enables AI-generated narratives (the Echo)."
    echo "Without it, the simulation will use template-based narratives."
    echo ""
    echo "To install Ollama:"
    echo "  Visit https://ollama.ai"
    echo "  Or run: curl https://ollama.ai/install.sh | sh"
    echo ""
fi

# Make main.py executable
chmod +x main.py

echo ""
echo "═══════════════════════════════════════════════════════════════"
echo ""
echo "✓ Setup complete!"
echo ""
echo "To start the simulation:"
echo "  python main.py              # Interactive mode"
echo "  python main.py --auto 30    # Auto-run for 30 days"
echo "  python main.py --no-llm     # Run without LLM"
echo ""
echo "Read QUICKSTART.md for detailed instructions."
echo ""
echo "═══════════════════════════════════════════════════════════════"
