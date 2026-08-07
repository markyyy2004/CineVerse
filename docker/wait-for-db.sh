#!/usr/bin/env bash
# Script to wait for PostgreSQL and Redis service readiness before running backend app

set -eo pipefail

DB_HOST="${POSTGRES_HOST:-postgres}"
DB_PORT="${POSTGRES_PORT:-5432}"
REDIS_HOST="${REDIS_HOST:-redis}"
REDIS_PORT="${REDIS_PORT:-6379}"

echo "Waiting for PostgreSQL database (${DB_HOST}:${DB_PORT})..."
until nc -z "${DB_HOST}" "${DB_PORT}" 2>/dev/null || (exec 6<"/dev/tcp/${DB_HOST}/${DB_PORT}") 2>/dev/null; do
  echo "PostgreSQL is unavailable - sleeping 2s..."
  sleep 2
done
echo "PostgreSQL is UP and ready to accept connections!"

echo "Waiting for Redis cache (${REDIS_HOST}:${REDIS_PORT})..."
until nc -z "${REDIS_HOST}" "${REDIS_PORT}" 2>/dev/null || (exec 6<"/dev/tcp/${REDIS_HOST}/${REDIS_PORT}") 2>/dev/null; do
  echo "Redis is unavailable - sleeping 1s..."
  sleep 1
done
echo "Redis is UP and ready!"

echo "Executing start command: $@"
exec "$@"
