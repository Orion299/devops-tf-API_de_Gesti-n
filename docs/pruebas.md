# 6. Pruebas unitarias

Framework: **Jest 29** + **supertest**. Patrón **AAA** (Arrange → Act → Assert) en cada caso. Ubicación: `tests/api.test.js`, separado de `src/`.

| # | Prueba | Cubre |
|---|---|---|
| 1 | Crea producto con stock actual = inicial | POST /products |
| 2 | SKU duplicado responde 409 | Regla de negocio |
| 3 | Stock negativo responde 400 | Validación de entrada |
| 4 | Entrada aumenta el stock | POST /movements |
| 5 | Salida mayor al stock responde 400 y no modifica stock | Regla crítica |
| 6 | Movimiento de producto inexistente responde 404 | Regla de negocio |
| 7 | GET /products refleja el stock tras movimientos | Consulta y persistencia |
| 8 | GET /products/:sku/movements devuelve el historial | Historial |
| 9 | GET /alerts solo incluye productos bajo el mínimo | Alertas |
| 10 | GET /health reporta servicio y BD | Healthcheck |
| 11 | GET /metrics expone métricas Prometheus | Observabilidad |

Aislamiento: `beforeEach` crea una base SQLite en memoria (`:memory:`), por lo que ninguna prueba depende del orden ni de datos previos.

Resultado local:

```text
Test Suites: 1 passed, 1 total
Tests:       11 passed, 11 total
Tiempo:      1.48 s
```

El stage 2 del pipeline ejecuta `npm run test:coverage -- --ci`; si un test falla, el pipeline se detiene antes del análisis de calidad.
