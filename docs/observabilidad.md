# 9. Observabilidad

## Logs estructurados

El servidor emite logs en JSON con `level`, `message`, `port` y `version`. Los errores incluyen `message` y `stack`. Este formato facilita la ingestión por CloudWatch, Loki o cualquier agregador.

## Métricas

`GET /metrics` expone, en formato Prometheus:

| Métrica | Tipo | Significado |
|---|---|---|
| `http_requests_total{method,route,status}` | counter | Peticiones por método, ruta y código |
| `http_request_duration_seconds_{sum,count}` | summary | Latencia acumulada y número de observaciones |
| `inventory_products_total` | gauge | Productos registrados |
| `inventory_units_total` | gauge | Unidades disponibles |
| `inventory_low_stock_total` | gauge | Productos bajo el mínimo |
| `inventory_movements_total` | counter | Movimientos registrados |
| `process_uptime_seconds` | gauge | Tiempo de vida del proceso |
| `process_resident_memory_bytes` | gauge | Memoria residente |

Prometheus hace scrape cada 5 s al job `inventarios-api`, además de `prometheus` y `node-exporter`.

## Dashboard Grafana

Provisionado automáticamente desde `monitoring/grafana/`: datasource `prometheus-inventarios` y dashboard `API de Inventarios - DevOps Final` con ocho paneles: servicio arriba, productos, productos bajo mínimo, movimientos, peticiones/s por ruta y estado, unidades, CPU del nodo y latencia media.

Acceso: `http://localhost:3001` (local) o `http://54.237.241.234:3001` (producción), usuario `admin` y contraseña definida en `GRAFANA_ADMIN_PASSWORD`.

**Análisis:** el panel de peticiones permite correlacionar picos de tráfico con latencia; `inventory_low_stock_total` dispara la alerta de reposición del reto; `up{job="inventarios-api"}` es la señal primaria de disponibilidad junto con `/health`.
