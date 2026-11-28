# Guion de demo en vivo (15 minutos)

## 0. Preparación (antes de la demo)

- Repo privado `devops-tf-dama` con `cesarpalacios` como colaborador.
- EC2 encendida y Secrets configurados.
- Grafana abierta con el dashboard `API de Inventarios - DevOps Final`.

## 1. El código (3 min)

```bash
npm test          # 11 pruebas AAA en verde
npm run lint      # sin errores
npm start         # API en :3000
```

Mostrar `src/app.js` y explicar las reglas: 409 duplicado, 404 inexistente, 400 salida mayor al stock.

## 2. Contenedores (3 min)

```bash
docker compose up -d
docker compose ps
curl http://localhost:3000/health
```

Mostrar los cuatro servicios y el volumen de SQLite.

## 3. Pipeline real (5 min)

Hacer un push pequeño a `main` y abrir Actions. Recorrer los seis stages en orden: Build, Test, Lint, Artifact, Release, Deploy. Mostrar la imagen en GHCR y el Release `v1.0.0`.

## 4. Observabilidad (2 min)

```bash
BASE_URL=http://localhost:3000 bash scripts/smoke.sh
```

Actualizar Grafana y mostrar peticiones, latencia y stock.

## 5. Producción (2 min)

```bash
curl http://<EC2_HOST>:3000/health
curl http://<EC2_HOST>:3000/alerts
```

Explicar que el despliegue se hace por SSH desde el runner y que los secretos nunca están en el repo.

## Preguntas probables del docente

- ¿Por qué SQLite integrado? Sin módulos nativos, build reproducible en Alpine.
- ¿Cómo se evita stock negativo? Transacción y validación antes del UPDATE.
- ¿Qué pasa si falla un test? El pipeline se detiene; no hay artefacto ni deploy.
- ¿Dónde están los secrets? En GitHub Secrets y en `~/.aws/credentials` con permisos 600.
- ¿Cómo se firma un commit? Con `git config --local` a nombre de la integrante.
