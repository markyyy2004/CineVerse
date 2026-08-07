#!/usr/bin/env bash
# CineVerse Health Check Script for Container & Orchestration Monitoring

set -eo pipefail

HOST="${1:-http://localhost:8000}"
HEALTH_ENDPOINT="${HOST}/api/v1/health"

echo "Checking CineVerse backend health at ${HEALTH_ENDPOINT}..."

RESPONSE=$(curl -s -o /dev/null -w "%{http_code}" "${HEALTH_ENDPOINT}" || echo "000")

if [ "$RESPONSE" -eq 200 ]; then
    echo "CineVerse service is HEALTHY (HTTP 200)"
    exit 0
else
    echo "CineVerse service is UNHEALTHY (HTTP ${RESPONSE})"
    exit 1
fi
