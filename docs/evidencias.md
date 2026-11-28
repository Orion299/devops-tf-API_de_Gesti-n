# 13. Anexos — evidencias

Las siguientes evidencias se capturan al ejecutar el pipeline en GitHub y al desplegar en EC2:

1. Ejecución del workflow con los seis stages en verde (`Actions` → `DevOps Pipeline - API de Inventarios`).
2. Salida del stage 2 con `Tests: 11 passed, 11 total`.
3. Salida del stage 3 con ESLint y `found 0 vulnerabilities`.
4. Imagen publicada en GHCR con tags `sha-*`, `latest` y `v1.0.0`.
5. GitHub Release `v1.0.0` con notas y artefacto `source.tar.gz`.
6. Respuesta de `http://54.237.241.234:3000/health` con `status: ok` y `db: ok`.
7. Dashboard de Grafana con tráfico real después de `scripts/smoke.sh`.
8. Captura de `docker compose ps` con los cuatro servicios activos.

## Despliegue verificado

- Instancia `i-00691bae5bcdf3efd` (Amazon Linux 2023, `t3.small`, `us-east-1`), IP pública **54.237.241.234**.
- Cuatro contenedores activos: `inventarios-api` (healthy), `inventarios-prometheus`, `inventarios-grafana` y `inventarios-node-exporter`.
- Prometheus: job `inventarios-api` en estado `up`; Grafana `/api/health` responde HTTP 200.
- Tráfico generado con `BASE_URL=http://54.237.241.234:3000 bash scripts/smoke.sh`; `/metrics` mostró `inventory_products_total 1` e `inventory_movements_total 1`.

> Pendiente: configurar los Secrets `EC2_HOST`, `EC2_USER` y `EC2_SSH_KEY` en GitHub para que el pipeline pueda redesplegar automáticamente, y capturar el dashboard de Grafana.
