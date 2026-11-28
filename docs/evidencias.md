# 13. Anexos — evidencias

Las siguientes evidencias se capturan al ejecutar el pipeline en GitHub y al desplegar en EC2:

1. Ejecución del workflow con los seis stages en verde (`Actions` → `DevOps Pipeline - API de Inventarios`).
2. Salida del stage 2 con `Tests: 11 passed, 11 total`.
3. Salida del stage 3 con ESLint y `found 0 vulnerabilities`.
4. Imagen publicada en GHCR con tags `sha-*`, `latest` y `v1.0.0`.
5. GitHub Release `v1.0.0` con notas y artefacto `source.tar.gz`.
6. Respuesta de `http://<EC2_HOST>:3000/health` con `status: ok` y `db: ok`.
7. Dashboard de Grafana con tráfico real después de `scripts/smoke.sh`.
8. Captura de `docker compose ps` con los cuatro servicios activos.

> Este archivo se completará con las capturas una vez que el repo esté privado, el tag publicado y la EC2 configurada.
