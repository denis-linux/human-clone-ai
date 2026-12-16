#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/runtime/WeKnora"
docker compose -f docker-compose.yml -f compose.work-ai.yml stop
