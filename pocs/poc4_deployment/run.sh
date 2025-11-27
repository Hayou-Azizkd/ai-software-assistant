#!/usr/bin/env bash
set -e

# Usage: ./run.sh [domain] [language]
# Examples: ./run.sh ecommerce python, ./run.sh hospital node

DOMAIN="${1:-ecommerce}"
LANGUAGE="${2:-python}"

cd "$(dirname "$0")/../.."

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
            echo "Usage: $0 [domain] [language]"
            exit 1
        fi
        ;;
esac

# Use architecture file as input (DevOps agent works from architecture, not code)
INPUT_FILE="pocs/poc2_architecture/output/${DOMAIN_NAME}/architecture.md"
if [ ! -f "$INPUT_FILE" ]; then
    echo "ERROR: Architecture not found at $INPUT_FILE"
    echo "Please run PoC #2 first: cd pocs/poc2_architecture && ./run.sh $DOMAIN"
    exit 1
fi

OUTPUT_DIR="pocs/poc4_deployment/output/${DOMAIN_NAME}"
mkdir -p "$OUTPUT_DIR"

echo "===================="
echo "PoC #4: Deployment Configuration - $DOMAIN_NAME ($LANGUAGE)"
echo "===================="
echo "Input:  $INPUT_FILE"
echo "Output: $OUTPUT_DIR"
echo ""
echo "Starting DevOps Agent..."

python3 -m src.run_poc \
    --poc 4 \
    --input "$INPUT_FILE" \
    --output "$OUTPUT_DIR/" \
    --language "$LANGUAGE"

echo ""
echo "===================="
echo "PoC #4 Complete!"
echo "===================="
echo "✓ Check output at: $OUTPUT_DIR/"

