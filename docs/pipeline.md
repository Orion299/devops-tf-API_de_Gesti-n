# 5. Pipeline CI/CD (6 stages)

Archivo: `.github/workflows/ci-cd.yml`.

Se dispara con `push` a `main`, `push` de tags `v*` y `pull_request` a `main`. Las etapas encadenan con `needs`; si una falla, las siguientes no se ejecutan.

| # | Stage | Acciones principales | Criterio de éxito |
|---|---|---|---|
| 1 | Build | `npm ci`, `docker build`, `npm ls` | La imagen construye y las dependencias resuelven |
| 2 | Test | `npm run test:coverage -- --ci`, sube `coverage/` | 11 tests pasan |
| 3 | Lint | ESLint, `npm audit --omit=dev --audit-level=high`, `scripts/check-secrets.sh` | 0 errores de lint, 0 vulnerabilidades altas, 0 secretos |
| 4 | Artifact | Login GHCR, Buildx, push de imagen `sha-*`, `latest` y `v*`, Trivy (paquetes del sistema), `source.tar.gz` | Imagen publicada y sin vulnerabilidades HIGH/CRITICAL sin parche |
| 5 | Release | Descarga el artefacto y crea GitHub Release con `RELEASE_NOTES.md` al pushear `v1.0.0` | Release visible con el tag y el tarball adjunto |
| 6 | Deploy | Copia compose/monitoring/k8s a EC2, `docker login`, `docker pull`, `docker compose up -d`, verifica `/health` | `/health` responde 200 públicamente; si faltan Secrets, el job los omite y lo reporta |

## Evidencia de ejecución (local, previa al push)

```text
> npm run lint   → sin errores
> npm test       → Test Suites: 1 passed · Tests: 11 passed · 1.48 s
> docker build   → imagen inventarios-api:local creada
> /health        → {"status":"ok","db":"ok","version":"1.0.0",...}
> /metrics       → inventory_products_total 1, inventory_movements_total 1
```

Las capturas de las ejecuciones en GitHub Actions se anexan en `docs/evidencias.md` una vez publicado el repo.
