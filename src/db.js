const fs = require('node:fs');
const path = require('node:path');
const { DatabaseSync } = require('node:sqlite');

const SCHEMA = `
  CREATE TABLE IF NOT EXISTS products (
    sku           TEXT PRIMARY KEY,
    nombre        TEXT NOT NULL,
    stock_inicial INTEGER NOT NULL CHECK (stock_inicial >= 0),
    stock_minimo  INTEGER NOT NULL CHECK (stock_minimo >= 0),
    stock_actual  INTEGER NOT NULL DEFAULT 0 CHECK (stock_actual >= 0),
    created_at    TEXT NOT NULL DEFAULT (datetime('now'))
  );

  CREATE TABLE IF NOT EXISTS movements (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    sku        TEXT NOT NULL REFERENCES products(sku),
    tipo       TEXT NOT NULL CHECK (tipo IN ('entrada', 'salida')),
    cantidad   INTEGER NOT NULL CHECK (cantidad > 0),
    created_at TEXT NOT NULL DEFAULT (datetime('now'))
  );

  CREATE INDEX IF NOT EXISTS idx_movements_sku ON movements(sku);
`;

function createDatabase(dbPath = process.env.DB_PATH || path.join(process.cwd(), 'data', 'inventory.db')) {
  if (dbPath !== ':memory:') {
    fs.mkdirSync(path.dirname(path.resolve(dbPath)), { recursive: true });
  }
  const db = new DatabaseSync(dbPath);
  db.exec('PRAGMA foreign_keys = ON;');
  migrate(db);
  return db;
}

function migrate(db) {
  db.exec(SCHEMA);
  return db;
}

module.exports = { createDatabase, migrate };
