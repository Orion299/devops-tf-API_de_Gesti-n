const express = require('express');
const { createDatabase } = require('./db');
const { Metrics } = require('./metrics');

const SKU_PATTERN = /^[A-Za-z0-9._-]{1,64}$/;
const VERSION = process.env.APP_VERSION || '1.0.0';

function isPositiveInteger(value) {
  return Number.isInteger(value) && value >= 0;
}

function badRequest(res, message) {
  return res.status(400).json({ error: message });
}

function createApp({ db, metrics = new Metrics() } = {}) {
  const database = db || createDatabase();
  const app = express();

  app.disable('x-powered-by');
  app.use(express.json({ limit: '1mb' }));

  app.use((req, res, next) => {
    const started = process.hrtime.bigint();
    res.on('finish', () => {
      const seconds = Number(process.hrtime.bigint() - started) / 1e9;
      const route = req.route ? req.route.path : req.path;
      metrics.observeRequest(req.method, route, res.statusCode, seconds);
    });
    next();
  });

  app.post('/products', (req, res) => {
    const { sku, nombre, stock_inicial, stock_minimo } = req.body || {};

    if (typeof sku !== 'string' || !SKU_PATTERN.test(sku.trim())) {
      return badRequest(res, 'sku debe ser una cadena de 1 a 64 caracteres alfanuméricos, punto, guion o guion bajo');
    }
    if (typeof nombre !== 'string' || nombre.trim().length === 0) {
      return badRequest(res, 'nombre es obligatorio');
    }
    if (!isPositiveInteger(stock_inicial) || !isPositiveInteger(stock_minimo)) {
      return badRequest(res, 'stock_inicial y stock_minimo deben ser enteros >= 0');
    }

    const cleanSku = sku.trim();
    const existing = database.prepare('SELECT sku FROM products WHERE sku = ?').get(cleanSku);
    if (existing) {
      return res.status(409).json({ error: 'El SKU ya existe', sku: cleanSku });
    }

    database.prepare(`
      INSERT INTO products (sku, nombre, stock_inicial, stock_minimo, stock_actual)
      VALUES (?, ?, ?, ?, ?)
    `).run(cleanSku, nombre.trim(), stock_inicial, stock_minimo, stock_inicial);

    const product = database.prepare('SELECT * FROM products WHERE sku = ?').get(cleanSku);
    return res.status(201).json(product);
  });

  app.get('/products', (_req, res) => {
    const products = database.prepare(`
      SELECT sku, nombre, stock_inicial, stock_minimo, stock_actual, created_at
      FROM products ORDER BY sku
    `).all();
    return res.status(200).json(products);
  });

  app.post('/movements', (req, res) => {
    const { sku, tipo, cantidad } = req.body || {};

    if (typeof sku !== 'string' || !SKU_PATTERN.test(sku.trim())) {
      return badRequest(res, 'sku inválido');
    }
    if (tipo !== 'entrada' && tipo !== 'salida') {
      return badRequest(res, 'tipo debe ser "entrada" o "salida"');
    }
    if (!Number.isInteger(cantidad) || cantidad <= 0) {
      return badRequest(res, 'cantidad debe ser un entero > 0');
    }

    const cleanSku = sku.trim();
    const product = database.prepare('SELECT sku, stock_actual FROM products WHERE sku = ?').get(cleanSku);
    if (!product) {
      return res.status(404).json({ error: 'Producto no encontrado', sku: cleanSku });
    }
    if (tipo === 'salida' && cantidad > product.stock_actual) {
      return badRequest(res, 'Salida mayor al stock actual');
    }

    const delta = tipo === 'entrada' ? cantidad : -cantidad;
    try {
      database.exec('BEGIN');
      database.prepare('INSERT INTO movements (sku, tipo, cantidad) VALUES (?, ?, ?)').run(cleanSku, tipo, cantidad);
      database.prepare('UPDATE products SET stock_actual = stock_actual + ? WHERE sku = ?').run(delta, cleanSku);
      database.exec('COMMIT');
    } catch (error) {
      database.exec('ROLLBACK');
      throw error;
    }

    const updated = database.prepare('SELECT stock_actual FROM products WHERE sku = ?').get(cleanSku);
    return res.status(201).json({
      sku: cleanSku,
      tipo,
      cantidad,
      stock_actual: updated.stock_actual,
      mensaje: 'Movimiento registrado'
    });
  });

  app.get('/products/:sku/movements', (req, res) => {
    const product = database.prepare('SELECT sku FROM products WHERE sku = ?').get(req.params.sku);
    if (!product) {
      return res.status(404).json({ error: 'Producto no encontrado', sku: req.params.sku });
    }
    const movements = database.prepare(`
      SELECT id, sku, tipo, cantidad, created_at FROM movements WHERE sku = ? ORDER BY id ASC
    `).all(req.params.sku);
    return res.status(200).json(movements);
  });

  app.get('/alerts', (_req, res) => {
    const alerts = database.prepare(`
      SELECT sku, nombre, stock_actual, stock_minimo
      FROM products WHERE stock_actual < stock_minimo ORDER BY sku
    `).all();
    return res.status(200).json(alerts);
  });

  app.get('/health', (_req, res) => {
    let dbOk = true;
    try {
      database.prepare('SELECT 1 AS ok').get();
    } catch (_error) {
      dbOk = false;
    }
    return res.status(dbOk ? 200 : 503).json({
      status: dbOk ? 'ok' : 'degraded',
      db: dbOk ? 'ok' : 'error',
      version: VERSION,
      uptime_seconds: Number(process.uptime().toFixed(2)),
      timestamp: new Date().toISOString()
    });
  });

  app.get('/metrics', (_req, res) => {
    res.type('text/plain; version=0.0.4; charset=utf-8');
    return res.status(200).send(metrics.render(database));
  });

  app.use((_req, res) => res.status(404).json({ error: 'Ruta no encontrada' }));

  app.use((err, _req, res, _next) => {
    if (err instanceof SyntaxError && 'body' in err) {
      return badRequest(res, 'JSON inválido');
    }
    console.error(JSON.stringify({ level: 'error', message: err.message, stack: err.stack }));
    return res.status(500).json({ error: 'Error interno del servidor' });
  });

  app.locals.db = database;
  app.locals.metrics = metrics;
  return app;
}

module.exports = { createApp, VERSION };
