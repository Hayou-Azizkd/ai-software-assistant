#!/usr/bin/env bash
set -e

# Usage: ./run.sh [domain] [language] [--skip-tests]
# Examples:
#   ./run.sh ecommerce python
#   ./run.sh hospital node --skip-tests
#   ./run.sh school java --skip-tests

DOMAIN="${1:-ecommerce}"
LANGUAGE="${2:-python}"
SKIP_TESTS=""

# Check for --skip-tests flag in any position
for arg in "$@"; do
    if [ "$arg" = "--skip-tests" ]; then
        SKIP_TESTS="--skip-tests"
    fi
done

cd "$(dirname "$0")/../.."

# Map domain names to brief files
case "$DOMAIN" in
    ecommerce|ecommerce_platform)
        BRIEF_FILE="data/examples/briefs/ecommerce_platform.txt"
        DOMAIN_NAME="ecommerce"
        ;;
    hospital|hospital_management)
        BRIEF_FILE="data/examples/briefs/hospital_management.txt"
        DOMAIN_NAME="hospital"
        ;;
    hotel|hotel_booking)
        BRIEF_FILE="data/examples/briefs/hotel_booking.txt"
        DOMAIN_NAME="hotel"
        ;;
    school|school_management)
        BRIEF_FILE="data/examples/briefs/school_management.txt"
        DOMAIN_NAME="school"
        ;;
    restaurant|restaurant_management)
        BRIEF_FILE="data/examples/briefs/restaurant_management.txt"
        DOMAIN_NAME="restaurant"
        ;;
    project|project_management)
        BRIEF_FILE="data/examples/briefs/project_management.txt"
        DOMAIN_NAME="project"
        ;;
    library)
        BRIEF_FILE="data/examples/library_brief_simple.txt"
        DOMAIN_NAME="library"
        ;;
    *)
        # Check if it's a custom file path
        if [ -f "$DOMAIN" ]; then
            BRIEF_FILE="$DOMAIN"
            DOMAIN_NAME="custom"
        else
            echo "ERROR: Unknown domain '$DOMAIN'"
            echo ""
            echo "Available domains:"
            echo "  - ecommerce"
            echo "  - hospital"
            echo "  - hotel"
            echo "  - school"
            echo "  - restaurant"
            echo "  - project"
            echo "  - library"
            echo ""
            echo "Or provide a path to a custom brief file"
            echo ""
            echo "Usage: $0 [domain] [language] [--skip-tests]"
            echo "  domain:   ecommerce (default), hospital, hotel, school, restaurant, project, library"
            echo "  language: python (default), node, java"
            echo "  --skip-tests: Skip test execution (optional)"
            exit 1
        fi
        ;;
esac

# Verify brief file exists
if [ ! -f "$BRIEF_FILE" ]; then
    echo "ERROR: Brief file not found at $BRIEF_FILE"
    exit 1
fi

# Create domain-specific output directory
OUTPUT_DIR="pocs/poc5_end_to_end/output/${DOMAIN_NAME}"
mkdir -p "$OUTPUT_DIR"

echo "========================================="
echo "PoC #5: $DOMAIN_NAME ($LANGUAGE)"
echo "========================================="
echo "Input:  $BRIEF_FILE"
echo "Output: $OUTPUT_DIR"
echo ""
echo "Starting Full Orchestrated Workflow..."
echo "This may take 5-10 minutes..."
echo ""

# Determine Python executable (prefer venv if it exists)
if [ -f ".venv/bin/python" ]; then
    PYTHON_CMD=".venv/bin/python"
elif [ -f "venv/bin/python" ]; then
    PYTHON_CMD="venv/bin/python"
else
    PYTHON_CMD="python3"
fi

# Run complete workflow
$PYTHON_CMD -m src.run_poc \
    --poc 5 \
    --input "$BRIEF_FILE" \
    --output "$OUTPUT_DIR/" \
    --language "$LANGUAGE" \
    $SKIP_TESTS

echo ""
echo "========================================="
echo "PoC #5 Complete!"
echo "========================================="
echo "✓ Complete! Generated at: $OUTPUT_DIR"
echo ""
echo "Generated artifacts:"
echo "  - requirements.md"
echo "  - architecture.md"
echo "  - src/ (code)"
echo "  - deployment/ (configs)"

