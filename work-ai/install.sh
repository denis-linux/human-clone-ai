#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
umask 077
for x in git docker python3 curl; do command -v "$x" >/dev/null || { echo "Missing approved prerequisite: $x"; exit 1; }; done
docker compose version
docker info >/dev/null
if [ ! -d runtime/WeKnora/.git ]; then
 mkdir -p runtime
 git clone --depth 1 --branch "${WEKNORA_REF:-v0.9.1}" https://github.com/Tencent/WeKnora.git runtime/WeKnora
fi
cd runtime/WeKnora
git rev-parse HEAD
if [ ! -f .env ]; then
 python3 - <<'PY'
from pathlib import Path
import secrets,re
s=Path('.env.example').read_text()
values={'WEKNORA_VERSION':'v0.9.1','FRONTEND_PORT':'127.0.0.1:8090','APP_PORT':'127.0.0.1:8091','OLLAMA_BASE_URL':'http://ollama:11434','OLLAMA_OPTIONAL':'false','DB_PASSWORD':secrets.token_hex(24),'REDIS_PASSWORD':secrets.token_hex(24),'JWT_SECRET':secrets.token_hex(32),'LANGFUSE_PUBLIC_KEY':'','LANGFUSE_SECRET_KEY':'','LANGFUSE_ENABLED':'false','WEKNORA_SANDBOX_DOCKER_ENABLED':'false'}
for k,v in values.items():
 pattern=r'^'+re.escape(k)+r'=.*$'
 s=re.sub(pattern,lambda m:k+'='+v,s,flags=re.M) if re.search(pattern,s,re.M) else s+'
'+k+'='+v+'
'
Path('.env').write_text(s)
PY
fi
cat > compose.work-ai.yml <<'YAML'
services:
  ollama:
    image: ollama/ollama:latest
    volumes:
      - work_ai_models:/root/.ollama
volumes:
  work_ai_models:
YAML
dc(){ docker compose -f docker-compose.yml -f compose.work-ai.yml "$@"; }
dc config --quiet
dc pull
dc up -d ollama
for i in $(seq 1 60); do if dc exec -T ollama ollama list >/dev/null 2>&1; then break; fi; sleep 2; done
dc exec -T ollama ollama pull qwen3:4b
dc exec -T ollama ollama pull bge-m3
dc up -d
dc ps
echo 'Open http://127.0.0.1:8090 and configure local models qwen3:4b and bge-m3 in onboarding.'
echo 'Use synthetic data only until corporate approval.'
