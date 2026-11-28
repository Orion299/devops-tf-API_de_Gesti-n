# 13. Anexos — evidencias

## Ejecuciones reales del pipeline

| Run | Evento | Resultado | Enlace |
|---|---|---|---|
| 46086704089 | Push inicial | Falló en Trivy (falsos positivos de npm) | https://github.com/Orion299/devops-tf-API_de_Gesti-n/actions/runs/46086704089 |
| 46087159462 | Fix Trivy | Falló al empaquetar el artefacto | https://github.com/Orion299/devops-tf-API_de_Gesti-n/actions/runs/46087159462 |
| 46087383245 | Fix artefacto | Falló Deploy por falta de Secrets de EC2 | https://github.com/Orion299/devops-tf-API_de_Gesti-n/actions/runs/46087383245 |
| 46087634213 | Deploy condicional | **6 stages en verde** | https://github.com/Orion299/devops-tf-API_de_Gesti-n/actions/runs/46087634213 |
| 46087827679 | Tag v1.0.0 | **6 stages en verde + Release creado** | https://github.com/Orion299/devops-tf-API_de_Gesti-n/actions/runs/46087827679 |

## Evidencias locales

```text
npm run lint        -> sin errores
npm test            -> 11 passed, 11 total (1.48 s)
docker build        -> inventarios-api:local construida
docker compose config -> configuración válida
/health             -> {"status":"ok","db":"ok","version":"1.0.0"}
/metrics            -> inventory_products_total 1 / inventory_movements_total 1
pdfinfo             -> informe-devops-final.pdf: 14 páginas
```

## Release

- Tag: `v1.0.0`
- GitHub Release: https://github.com/Orion299/devops-tf-API_de_Gesti-n/releases/tag/v1.0.0
- Notas: `RELEASE_NOTES.md`
- Artefacto adjunto: `source.tar.gz`

## Pendiente de capturar

1. Respuesta de `http://<EC2_HOST>:3000/health` una vez configurada la instancia.
2. Dashboard de Grafana con tráfico generado por `scripts/smoke.sh`.
3. `docker compose ps` con los cuatro servicios activos en EC2.
