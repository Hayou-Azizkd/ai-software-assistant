#!/usr/bin/env bash
set -e

# Usage: ./run.sh [domain]
# Examples: ./run.sh ecommerce, ./run.sh hospital

DOMAIN="${1:-ecommerce}"

cd "$(dirname "$0")/../.."

# Check dependencies
if [ ! -f .env ]; then
    echo "ERROR: .env file not found"
    exit 1
fi

# Map domain name
case "$DOMAIN" in
    ecommerce|ecommerce_platform) DOMAIN_NAME="ecommerce" ;;
    hospital|hospital_management) DOMAIN_NAME="hospital" ;;
    hotel|hotel_booking) DOMAIN_NAME="hotel" ;;
    school|school_management) DOMAIN_NAME="school" ;;
    restaurant|restaurant_management) DOMAIN_NAME="restaurant" ;;
    project|project_management) DOMAIN_NAME="project" ;;
    library) DOMAIN_NAME="library" ;;
    *) 
        if [ -f "$DOMAIN" ]; then
            DOMAIN_NAME="custom"
        else
            echo "ERROR: Unknown domain '$DOMAIN'"
            echo "Available domains: ecommerce, hospital, hotel, school, restaurant, project, library"
            exit 1
        fi
        ;;
esac

# Use output from PoC1 if available, otherwise error
INPUT_FILE="pocs/poc1_requirements/output/${DOMAIN_NAME}/requirements.md"
if [ ! -f "$INPUT_FILE" ]; then
    echo "ERROR: Requirements not found at $INPUT_FILE"
    echo "Please run PoC #1 first: cd pocs/poc1_requirements && ./run.sh $DOMAIN"
    exit 1
fi

OUTPUT_DIR="pocs/poc2_architecture/output/${DOMAIN_NAME}"
mkdir -p "$OUTPUT_DIR"

echo "===================="
echo "PoC #2: Architecture Generation - $DOMAIN_NAME"
echo "===================="
echo "Input:  $INPUT_FILE"
echo "Output: $OUTPUT_DIR"
echo ""
echo "Starting Architecture Designer Agent..."

python3 -m src.run_poc \
    --poc 2 \
    --input "$INPUT_FILE" \
    --output "$OUTPUT_DIR/"

echo ""
echo "===================="
echo "PoC #2 Complete!"
echo "===================="
echo "✓ Check output at: $OUTPUT_DIR/architecture.md"

