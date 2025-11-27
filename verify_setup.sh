#!/usr/bin/env bash

echo "========================================="
echo "AI-Agent Project Setup Verification"
echo "========================================="
echo ""

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

check_pass() {
    echo -e "${GREEN}✓${NC} $1"
}

check_fail() {
    echo -e "${RED}✗${NC} $1"
}

check_warn() {
    echo -e "${YELLOW}⚠${NC} $1"
}

# Check Python installation
echo "Checking Python installation..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    check_pass "Python installed: $PYTHON_VERSION"
else
    check_fail "Python 3 not found"
    exit 1
fi

# Check uv installation
echo ""
echo "Checking uv installation..."
if command -v uv &> /dev/null; then
    UV_VERSION=$(uv --version)
    check_pass "uv installed: $UV_VERSION (recommended)"
else
    check_warn "uv not installed (recommended for faster package management)"
    echo "  Install: curl -LsSf https://astral.sh/uv/install.sh | sh"
    echo "  See SETUP_UV.md for details"
fi

# Check Docker installation
echo ""
echo "Checking Docker installation..."
if command -v docker &> /dev/null; then
    DOCKER_VERSION=$(docker --version)
    check_pass "Docker installed: $DOCKER_VERSION"
else
    check_warn "Docker not found (optional for local development)"
fi

# Check docker-compose
if command -v docker-compose &> /dev/null; then
    COMPOSE_VERSION=$(docker-compose --version)
    check_pass "docker-compose installed: $COMPOSE_VERSION"
else
    check_warn "docker-compose not found (optional)"
fi

# Check .env file
echo ""
echo "Checking environment configuration..."
if [ -f ".env" ]; then
    check_pass ".env file exists"
    
    if grep -q "OPENAI_API_KEY=your_openai_api_key_here" .env; then
        check_warn ".env file exists but OPENAI_API_KEY not configured"
        echo "  Please edit .env and add your actual API key"
    elif grep -q "OPENAI_API_KEY=sk-" .env; then
        check_pass "OPENAI_API_KEY appears to be configured"
    else
        check_warn "OPENAI_API_KEY may not be properly set in .env"
    fi
else
    check_fail ".env file not found"
    echo "  Run: cp .env.example .env"
    echo "  Then edit .env and add your OPENAI_API_KEY"
fi

# Check project structure
echo ""
echo "Checking project structure..."

REQUIRED_DIRS=(
    "src/agents"
    "src/orchestrator"
    "src/tools"
    "src/utils"
    "pocs/poc1_requirements"
    "pocs/poc2_architecture"
    "pocs/poc3_code_generation"
    "pocs/poc4_deployment"
    "pocs/poc5_end_to_end"
    "docker"
)

for dir in "${REQUIRED_DIRS[@]}"; do
    if [ -d "$dir" ]; then
        check_pass "Directory exists: $dir"
    else
        check_fail "Directory missing: $dir"
    fi
done

# Check key files
echo ""
echo "Checking key files..."

REQUIRED_FILES=(
    "requirements.txt"
    "pyproject.toml"
    "README.md"
    "src/orchestrator/coordinator.py"
    "src/agents/requirements_engineer.py"
    "src/run_poc.py"
    "docker/Dockerfile"
    "docker/docker-compose.yml"
)

for file in "${REQUIRED_FILES[@]}"; do
    if [ -f "$file" ]; then
        check_pass "File exists: $file"
    else
        check_fail "File missing: $file"
    fi
done

# Check PoC scripts
echo ""
echo "Checking PoC run scripts..."
for i in 1 2 3 4 5; do
    script="pocs/poc${i}_*/run.sh"
    if ls $script 1> /dev/null 2>&1; then
        if [ -x $(ls $script) ]; then
            check_pass "PoC $i run script exists and is executable"
        else
            check_warn "PoC $i run script exists but not executable"
            echo "  Run: chmod +x pocs/poc${i}_*/run.sh"
        fi
    else
        check_fail "PoC $i run script missing"
    fi
done

# Check input files
echo ""
echo "Checking PoC input files..."
if [ -f "pocs/poc1_requirements/input/brief.txt" ]; then
    check_pass "PoC1 input file exists"
else
    check_warn "PoC1 input file missing"
    echo "  Sample brief available at: data/examples/library_brief_simple.txt"
fi

if [ -f "pocs/poc5_end_to_end/input/brief.txt" ]; then
    check_pass "PoC5 input file exists"
else
    check_warn "PoC5 input file missing"
fi

# Docker validation
echo ""
echo "Validating Docker configuration..."
if command -v docker-compose &> /dev/null; then
    cd docker
    if docker-compose config > /dev/null 2>&1; then
        check_pass "docker-compose.yml syntax is valid"
    else
        check_fail "docker-compose.yml has syntax errors"
    fi
    cd ..
fi

# Summary
echo ""
echo "========================================="
echo "Verification Complete"
echo "========================================="
echo ""
echo "Next steps:"
echo "1. Ensure .env file has your OPENAI_API_KEY"
echo "2. Install Python dependencies: pip install -r requirements.txt"
echo "3. Run a PoC: cd pocs/poc1_requirements && ./run.sh"
echo "4. Or build Docker: cd docker && docker-compose up --build"
echo ""

