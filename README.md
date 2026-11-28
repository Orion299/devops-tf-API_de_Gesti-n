# API de Gestión de Inventarios — Trabajo Final DevOps 2026-2

**Curso:** DevOps & Automatización · Universidad Nacional de Colombia, Sede Manizales
**Reto asignado:** Reto 11 — API de Gestión de Inventarios (Node + SQLite)
**Integrantes:** Mariana Alzate Soto, Daniela López Trujillo
**Entrega final:** martes 9 de diciembre de 2026

## Descripción

API REST para inventario de tienda: productos con stock mínimo, entradas y salidas de mercancía y alertas de reposición. El código base se construyó desde el enunciado; este repositorio contiene además el ecosistema DevOps completo.

## Endpoints

| Método | Ruta | Descripción |
|---|---|---|
| POST | `/products` | Crear producto `{sku, nombre, stock_inicial, stock_minimo}` |
| GET | `/products` | Listar productos con stock actual |
| POST | `/movements` | Registrar `{sku, tipo: entrada\|salida, cantidad}` |
| GET | `/products/:sku/movements` | Historial de movimientos |
| GET | `/alerts` | Productos con stock por debajo del mínimo |
| GET | `/health` | Estado del servicio + base de datos |
| GET | `/metrics` | Métricas en formato Prometheus |

### Reglas de negocio

- Salida mayor al stock actual → `400`, sin stock negativo.
- SKU duplicado → `409`.
- Movimiento de producto inexistente → `404`.
- `/alerts` solo incluye `stock_actual < stock_minimo`.

## Arranque local

```bash
npm ci
npm test          # 11 pruebas AAA
npm run lint
npm start         # http://localhost:3000/health
```

O con Docker Compose (API + Prometheus + Grafana + Node Exporter):

```bash
cp .env.example .env
docker compose up -d
# API:      http://localhost:3000
# Prometheus: http://localhost:9090
# Grafana:    http://localhost:3001  (admin / GRAFANA_ADMIN_PASSWORD)
```

## Pipeline (6 stages)

`Build → Test → Lint/DevSecOps → Artifact → Release → Deploy en EC2`

El pipeline está en `.github/workflows/ci-cd.yml`. Si cualquier etapa falla, las siguientes se detienen. El Release `v1.0.0` se crea al pushear el tag; el Deploy publica `/health` en EC2.

### Secrets necesarios en GitHub (Settings → Secrets and variables → Actions)

| Secret | Uso |
|---|---|
| `GHCR_TOKEN` | PAT con `read:packages` para que EC2 descargue la imagen |
| `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` | Credenciales AWS con permisos EC2 |
| `EC2_HOST`, `EC2_USER`, `EC2_SSH_KEY` | Instancia y llave privada SSH para despliegue |

`GITHUB_TOKEN` lo provee GitHub automáticamente para publicar en GHCR y crear el Release.

## Estructura

```
src/                 API (app.js, server.js, db.js, metrics.js)
tests/               Pruebas unitarias AAA (Jest + supertest)
monitoring/          Prometheus, datasource y dashboard de Grafana
k8s/                 Deployment + Service para k3s en EC2
scripts/             smoke.sh y check-secrets.sh
docs/                Documentación del proceso e informe PDF
.github/workflows/   Pipeline CI/CD
```

## Documentación

- [Arquitectura](docs/arquitectura.md)
- [Gestión del repositorio](docs/repositorio.md)
- [Pipeline CI/CD](docs/pipeline.md)
- [Pruebas](docs/pruebas.md)
- [Contenerización](docs/contenerizacion.md)
- [Despliegue](docs/despliegue.md)
- [Observabilidad](docs/observabilidad.md)
- [Seguridad DevSecOps](docs/seguridad.md)
- [Cultura CALMS](docs/cultura.md)
- [Informe PDF](docs/informe-devops-final.pdf)
