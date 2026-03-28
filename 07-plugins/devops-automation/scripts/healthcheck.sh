#!/bin/bash
# Health check script for deployed services
set -euo pipefail

URL="${1:-http://localhost:3000/health}"
MAX_RETRIES=5
RETRY_INTERVAL=5

for i in $(seq 1 $MAX_RETRIES); do
    if curl -sf "$URL" > /dev/null 2>&1; then
        echo "Health check passed on attempt $i"
        exit 0
    fi
    echo "Attempt $i failed, retrying in ${RETRY_INTERVAL}s..."
    sleep $RETRY_INTERVAL
done

echo "Health check failed after $MAX_RETRIES attempts"
exit 1
