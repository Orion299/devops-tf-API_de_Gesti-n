#!/usr/bin/env bash
# Prueba rápida contra /health. Uso: BASE_URL=http://IP:3000 ./scripts/smoke.sh
set -euo pipefail
BASE_URL="${BASE_URL:-http://localhost:3000}"

echo "Verificando ${BASE_URL}/health ..."
respuesta="$(curl --fail --silent --show-error "${BASE_URL}/health")"
echo "${respuesta}"

SKU="SMOKE-$(date +%s)"
curl --fail --silent --show-error -X POST "${BASE_URL}/products" \
  -H 'Content-Type: application/json' \
  -d "{\"sku\":\"${SKU}\",\"nombre\":\"Producto smoke\",\"stock_inicial\":5,\"stock_minimo\":2}" >/dev/null
curl --fail --silent --show-error -X POST "${BASE_URL}/movements" \
  -H 'Content-Type: application/json' \
  -d "{\"sku\":\"${SKU}\",\"tipo\":\"entrada\",\"cantidad\":3}" >/dev/null
echo "Humo OK: producto ${SKU} creado con entrada de 3 unidades"
