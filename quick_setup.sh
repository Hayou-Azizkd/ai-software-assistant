#!/usr/bin/env bash
# Quick setup script - run once per terminal session

echo "Setting up AI-Agent environment..."

# Add uv to PATH
export PATH="$HOME/.local/bin:$PATH"

# Activate virtual environment
if [ -d ".venv" ]; then
    source .venv/bin/activate
    echo "Virtual environment activated"
else
    echo "Virtual environment not found. Run: uv venv"
    exit 1
fi

# Verify setup
echo ""
echo "Environment ready!"
echo "  Python: $(python --version)"
echo "  uv: $(uv --version)"
echo ""
echo "You can now run PoCs:"
echo "  cd pocs/poc4_deployment && ./run.sh"

