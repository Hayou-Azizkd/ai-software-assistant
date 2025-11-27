#!/usr/bin/env bash
# Test all domains with a specific language

set -e

LANGUAGE="${1:-python}"

echo "========================================="
echo "Testing All 7 Domains with $LANGUAGE"
echo "========================================="
echo ""
echo "This will generate complete projects for:"
echo "  1. E-Commerce Platform"
echo "  2. Hospital Management"
echo "  3. Hotel Booking"
echo "  4. School Management"
echo "  5. Restaurant Management"
echo "  6. Project Management"
echo "  7. Library System"
echo ""
echo "Estimated time: 35-70 minutes (5-10 min per domain)"
echo ""
read -p "Press Enter to continue or Ctrl+C to cancel..."

START_TIME=$(date +%s)

for domain in ecommerce hospital hotel school restaurant project library; do
    echo ""
    echo "============================================"
    echo "Testing: $domain"
    echo "============================================"
    
    cd pocs/poc5_end_to_end
    ./run.sh "$domain" "$LANGUAGE"
    cd ../..
    
    echo "$domain complete"
done

END_TIME=$(date +%s)
DURATION=$((END_TIME - START_TIME))
MINUTES=$((DURATION / 60))
SECONDS=$((DURATION % 60))

echo ""
echo "========================================="
echo "All Domains Tested Successfully!"
echo "========================================="
echo "Total time: ${MINUTES}m ${SECONDS}s"
echo ""
echo "Check outputs at: pocs/poc5_end_to_end/output/"
echo ""
echo "Generated folders:"
for domain in ecommerce hospital hotel school restaurant project library; do
    echo "  - pocs/poc5_end_to_end/output/$domain/"
done



