function escapeLabel(value) {
  return String(value).replace(/\\/g, '\\\\').replace(/"/g, '\\"').replace(/\n/g, '\\n');
}

class Metrics {
  constructor() {
    this.httpRequests = new Map();
    this.httpDuration = new Map();
    this.startedAt = Date.now();
  }

  #key(method, route, status) {
    return `${method}|${route}|${status}`;
  }

  observeRequest(method, route, status, seconds) {
    const key = this.#key(method, route, status);
    this.httpRequests.set(key, (this.httpRequests.get(key) || 0) + 1);
    const durationKey = `${method}|${route}`;
    const current = this.httpDuration.get(durationKey) || { sum: 0, count: 0 };
    current.sum += seconds;
    current.count += 1;
    this.httpDuration.set(durationKey, current);
  }

  render(db) {
    const lines = [
      '# HELP http_requests_total Total de peticiones HTTP atendidas.',
      '# TYPE http_requests_total counter'
    ];
    for (const [key, value] of this.httpRequests) {
      const [method, route, status] = key.split('|');
      lines.push(`http_requests_total{method="${escapeLabel(method)}",route="${escapeLabel(route)}",status="${escapeLabel(status)}"} ${value}`);
    }

    lines.push('# HELP http_request_duration_seconds Duración de las peticiones HTTP.', '# TYPE http_request_duration_seconds summary');
    for (const [key, value] of this.httpDuration) {
      const [method, route] = key.split('|');
      const labels = `method="${escapeLabel(method)}",route="${escapeLabel(route)}"`;
      lines.push(`http_request_duration_seconds_sum{${labels}} ${value.sum.toFixed(6)}`);
      lines.push(`http_request_duration_seconds_count{${labels}} ${value.count}`);
    }

    const totals = db.prepare('SELECT COUNT(*) AS total, COALESCE(SUM(stock_actual), 0) AS unidades FROM products').get();
    const alerts = db.prepare('SELECT COUNT(*) AS total FROM products WHERE stock_actual < stock_minimo').get();
    const movements = db.prepare('SELECT COUNT(*) AS total FROM movements').get();

    lines.push(
      '# HELP inventory_products_total Número de productos registrados.',
      '# TYPE inventory_products_total gauge',
      `inventory_products_total ${totals.total}`,
      '# HELP inventory_units_total Unidades disponibles en inventario.',
      '# TYPE inventory_units_total gauge',
      `inventory_units_total ${totals.unidades}`,
      '# HELP inventory_low_stock_total Productos por debajo del stock mínimo.',
      '# TYPE inventory_low_stock_total gauge',
      `inventory_low_stock_total ${alerts.total}`,
      '# HELP inventory_movements_total Movimientos registrados.',
      '# TYPE inventory_movements_total counter',
      `inventory_movements_total ${movements.total}`,
      '# HELP process_uptime_seconds Tiempo de vida del proceso.',
      '# TYPE process_uptime_seconds gauge',
      `process_uptime_seconds ${((Date.now() - this.startedAt) / 1000).toFixed(2)}`,
      '# HELP process_resident_memory_bytes Memoria residente del proceso.',
      '# TYPE process_resident_memory_bytes gauge',
      `process_resident_memory_bytes ${process.memoryUsage().rss}`,
      ''
    );
    return lines.join('\n');
  }
}

module.exports = { Metrics, escapeLabel };
