#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/runtime/WeKnora"
docker compose -f docker-compose.yml -f compose.work-ai.yml ps
docker compose -f docker-compose.yml -f compose.work-ai.yml exec -T ollama ollama list
curl --fail --silent --show-error --max-time 10 -o /dev/null http://127.0.0.1:8090/
echo 'UI reachable; verify retrieval with synthetic documents in UI.'
