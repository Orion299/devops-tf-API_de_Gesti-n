# v1.0.0 - API de Inventarios

Primera versión funcional del trabajo final DevOps 2026-2.

## Incluye

- API REST de inventarios (Node 22 + Express + SQLite integrado).
- Endpoints: `/products`, `/movements`, `/products/:sku/movements`, `/alerts`, `/health`, `/metrics`.
- Reglas de negocio: SKU duplicado 409, movimiento inexistente 404, salida mayor al stock 400, alertas bajo stock mínimo.
- 11 pruebas unitarias con patrón AAA y cobertura.
- Dockerfile multi-etapa, `docker-compose.yml` con Prometheus, Grafana y Node Exporter.
- Pipeline de GitHub Actions con 6 stages: Build, Test, Lint, Artifact, Release y Deploy en EC2.
- Escaneo de dependencias, secretos e imagen con Trivy.
- Manifiestos Kubernetes (Deployment + Service) para EC2 con k3s.

## Verificación

- `GET /health` responde 200 con `db: ok`.
- `GET /metrics` expone métricas Prometheus de la API y del proceso.

Integrantes: Mariana Alzate Soto, Daniela López Trujillo.
