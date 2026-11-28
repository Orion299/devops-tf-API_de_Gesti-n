# 7. Contenerización

## Dockerfile desde cero

Etapa 1 (`deps`): `node:22-alpine`, copia `package.json` y `package-lock.json`, `npm ci --omit=dev`.
Etapa 2 (`runner`): `node:22-alpine`, crea usuario `nodejs`, directorio `/app/data`, copia solo `node_modules`, `package.json` y `src`, cambia a `USER nodejs`, `EXPOSE 3000`, `HEALTHCHECK` contra `/health` y `CMD node src/server.js`.

Decisiones:

- **Imagen base Alpine** para reducir tamaño y superficie de ataque.
- **Multi-etapa** para no incluir devDependencies ni caché de npm.
- **Usuario no root** para limitar privilegios en EC2.
- **HEALTHCHECK** para que Docker marque el contenedor como unhealthy si `/health` falla.
- **Lockfile** para builds reproducibles (`npm ci`).

## docker-compose.yml

Levanta cuatro servicios con un solo comando:

| Servicio | Imagen | Puerto | Rol |
|---|---|---|---|
| `api` | build local `devops-tf-inventarios:local` | 3000 | API + SQLite persistente en volumen |
| `prometheus` | `prom/prometheus:v2.54.1` | 9090 | Scrape cada 5 s a `api:3000/metrics` |
| `grafana` | `grafana/grafana:11.3.0` | 3001 | Dashboard provisionado |
| `node-exporter` | `prom/node-exporter:v1.8.2` | 9100 | Métricas de host |

Volúmenes: `inventory-data`, `prometheus-data`, `grafana-data`.

```bash
cp .env.example .env
docker compose up -d
docker compose ps
```

Verificación realizada: build correcto, contenedor iniciado, `/health` con `db: ok` y `/metrics` con contadores de producto y movimiento tras ejecutar `scripts/smoke.sh`.
