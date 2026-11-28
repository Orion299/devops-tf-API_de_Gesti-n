#!/usr/bin/env bash
# Escaneo simple de secretos: evita commitear .env o credenciales evidentes.
set -euo pipefail

if git ls-files --error-unmatch .env >/dev/null 2>&1; then
  echo "ERROR: el archivo .env está versionado" >&2
  exit 1
fi

patron='(AKIA[0-9A-Z]{16}|ghp_[A-Za-z0-9]{30,}|gho_[A-Za-z0-9]{30,}|-----BEGIN (RSA|OPENSSH|EC) PRIVATE KEY-----)'
if grep -rInE "$patron" \
    --exclude-dir=.git --exclude-dir=node_modules --exclude-dir=coverage \
    --exclude='*.lock' --exclude='package-lock.json' . ; then
  echo "ERROR: posible secreto encontrado en el código" >&2
  exit 1
fi

echo "Escaneo de secretos: OK"
