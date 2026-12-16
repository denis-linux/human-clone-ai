#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/runtime/WeKnora"
docker compose -f docker-compose.yml -f compose.work-ai.yml up -d
echo http://127.0.0.1:8090
