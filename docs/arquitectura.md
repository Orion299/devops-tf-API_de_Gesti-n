# 3. Arquitectura de la solución

## Componentes

| Componente | Tecnología | Función |
|---|---|---|
| API | Node.js 22 + Express 4 | Exponer los endpoints del reto |
| Persistencia | SQLite integrado (`node:sqlite`) | Products y movements con claves foráneas |
| Contenedor | Docker multi-etapa, usuario no root | Empaquetar la API |
| Orquestación local | Docker Compose | Levantar API + Prometheus + Grafana + Node Exporter |
| CI/CD | GitHub Actions | 6 stages secuenciales |
| Registro de imagen | GHCR | Imagen versionada por SHA, `latest` y `v1.0.0` |
| Producción | AWS EC2 + Docker Compose / k3s | `/health` público y manifiestos Kubernetes |
| Observabilidad | Prometheus + Grafana | Métricas, dashboard y logs estructurados |

## Diagrama (C4 simplificado)

```text
          ┌──────────────┐        ┌──────────────────────────┐
 Usuario  │  Cliente HTTP│───────▶│ API Express (EC2 / Docker)│
          └──────────────┘        │  /products /movements ...  │
                                  │  /health /metrics          │
                                  └────────────┬───────────────┘
                                               │ SQL
                                      ┌────────▼────────┐
                                      │ SQLite (volumen)│
                                      └─────────────────┘
                                               │ /metrics
                                      ┌────────▼────────┐
                                      │ Prometheus      │──▶ Grafana
                                      └─────────────────┘
```

## Decisiones de diseño

1. **SQLite integrado en Node 22** (`node:sqlite`) evita dependencias nativas y simplifica el Dockerfile; el volumen `inventory-data` persiste la BD entre despliegues.
2. **Transacciones en movimientos**: `BEGIN / INSERT / UPDATE / COMMIT` con `ROLLBACK` ante error, para que una salida rechazada nunca deje stock negativo ni movimiento huérfano.
3. **Métricas propias**: contadores de peticiones y latencia en memoria + gauges calculados desde SQLite en cada scrape. Evita una dependencia más y expone exactamente lo que el enunciado pide.
4. **Imagen multi-etapa**: las dependencias de desarrollo no viajan a la imagen final; se ejecuta como usuario `nodejs` (no root) y se añade `HEALTHCHECK`.
5. **Separación app/servidor**: `app.js` exporta la app (testeable con supertest) y `server.js` hace `listen`, para que los tests no abran puertos reales.
6. **Kubernetes opcional en EC2**: los manifiestos permiten desplegar con k3s cuando se requiera la evidencia del tema 7, manteniendo Docker Compose como ruta principal.
