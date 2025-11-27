#!/usr/bin/env bash
set -e

# Usage: ./run.sh [domain]
# Examples: ./run.sh ecommerce, ./run.sh hospital

DOMAIN="${1:-ecommerce}"

cd "$(dirname "$0")/../.."

# Check for .env file
if [ ! -f .env ]; then
    echo "ERROR: .env file not found. Please copy .env.example to .env and add your API key."
    exit 1
fi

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
            echo "Available domains: ecommerce, hospital, hotel, school, restaurant, project, library"
            echo "Usage: $0 [domain]"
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
OUTPUT_DIR="pocs/poc1_requirements/output/${DOMAIN_NAME}"
mkdir -p "$OUTPUT_DIR"

echo "===================="
echo "PoC #1: Requirements Engineering - $DOMAIN_NAME"
echo "===================="
echo "Input:  $BRIEF_FILE"
echo "Output: $OUTPUT_DIR"
echo ""
echo "Starting Requirements Engineer Agent..."

# Run the PoC
python3 -m src.run_poc \
    --poc 1 \
    --input "$BRIEF_FILE" \
    --output "$OUTPUT_DIR/"

echo ""
echo "===================="
echo "PoC #1 Complete!"
echo "===================="
echo "✓ Check output at: $OUTPUT_DIR/requirements.md"

