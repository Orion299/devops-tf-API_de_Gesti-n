# 1 y 2. Cultura CALMS y principios de automatización

**CALMS** se refleja así en el proyecto:

- **Culture:** dos integrantes comparten un repositorio, hacen PRs y dejan evidencia de las decisiones en `docs/`. La regla de honestidad del enunciado (defensa en vivo) se respeta documentando decisiones reales.
- **Automation:** todo lo repetible se automatizó: instalación, tests, lint, escaneos, versionado de imagen, Release y despliegue. No hay paso manual en el pipeline.
- **Lean:** se eliminó trabajo innecesario: SQLite integrado en Node evita un servicio de BD; el dashboard se aprovisiona como código; el mismo `docker-compose.yml` sirve en local y en EC2.
- **Measurement:** `/health`, `/metrics`, Prometheus y Grafana miden disponibilidad, latencia, stock y uso de recursos.
- **Sharing:** la documentación, el README y el informe PDF se versionan junto con el código para que cualquier integrante pueda explicar el sistema.

**Principios de automatización aplicados:** idempotencia (`npm ci`, `docker compose up -d`), fallo rápido (cada stage detiene los siguientes), reproducibilidad (lockfile e imágenes con tag por SHA) y seguridad por diseño (secrets fuera del repositorio).

## Objetivo general

Construir, desde cero, una API funcional y un ecosistema DevOps completo que permita llevar un cambio desde el commit hasta producción con evidencia automática en cada etapa, cumpliendo los diez temas del curso.
