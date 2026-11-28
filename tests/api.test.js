const request = require('supertest');
const { createDatabase } = require('../src/db');
const { createApp } = require('../src/app');

let app;
let db;

beforeEach(() => {
  db = createDatabase(':memory:');
  app = createApp({ db });
});

function crearProducto(sku = 'P-001', stockInicial = 10, stockMinimo = 3) {
  return request(app).post('/products').send({
    sku,
    nombre: 'Producto de prueba',
    stock_inicial: stockInicial,
    stock_minimo: stockMinimo
  });
}

describe('POST /products', () => {
  test('crea un producto con stock actual igual al inicial (AAA)', async () => {
    // Arrange
    const payload = { sku: 'P-001', nombre: 'Cuaderno', stock_inicial: 10, stock_minimo: 3 };

    // Act
    const response = await request(app).post('/products').send(payload);

    // Assert
    expect(response.status).toBe(201);
    expect(response.body.sku).toBe('P-001');
    expect(response.body.stock_actual).toBe(10);
  });

  test('rechaza SKU duplicado con 409 (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);

    // Act
    const response = await crearProducto('P-001', 5, 1);

    // Assert
    expect(response.status).toBe(409);
    expect(response.body.error).toMatch(/SKU ya existe/);
  });

  test('rechaza stock negativo con 400 (AAA)', async () => {
    // Arrange
    const payload = { sku: 'P-002', nombre: 'Lápiz', stock_inicial: -1, stock_minimo: 0 };

    // Act
    const response = await request(app).post('/products').send(payload);

    // Assert
    expect(response.status).toBe(400);
  });
});

describe('POST /movements', () => {
  test('registra una entrada y aumenta el stock (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);

    // Act
    const response = await request(app)
      .post('/movements')
      .send({ sku: 'P-001', tipo: 'entrada', cantidad: 5 });

    // Assert
    expect(response.status).toBe(201);
    expect(response.body.stock_actual).toBe(15);
  });

  test('rechaza salida mayor al stock y no deja stock negativo (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 4, 2);

    // Act
    const response = await request(app)
      .post('/movements')
      .send({ sku: 'P-001', tipo: 'salida', cantidad: 10 });
    const listado = await request(app).get('/products');

    // Assert
    expect(response.status).toBe(400);
    expect(listado.body[0].stock_actual).toBe(4);
  });

  test('responde 404 si el producto no existe (AAA)', async () => {
    // Arrange (sin productos)

    // Act
    const response = await request(app)
      .post('/movements')
      .send({ sku: 'NO-EXISTE', tipo: 'entrada', cantidad: 1 });

    // Assert
    expect(response.status).toBe(404);
  });
});

describe('Consultas y observabilidad', () => {
  test('GET /products lista el stock actual tras movimientos (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);
    await request(app).post('/movements').send({ sku: 'P-001',tipo: 'salida', cantidad: 4 });

    // Act
    const response = await request(app).get('/products');

    // Assert
    expect(response.status).toBe(200);
    expect(response.body).toHaveLength(1);
    expect(response.body[0].stock_actual).toBe(6);
  });

  test('GET /products/:sku/movements devuelve el historial (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);
    await request(app).post('/movements').send({ sku: 'P-001', tipo: 'entrada', cantidad: 2 });
    await request(app).post('/movements').send({ sku: 'P-001', tipo: 'salida', cantidad: 1 });

    // Act
    const response = await request(app).get('/products/P-001/movements');

    // Assert
    expect(response.status).toBe(200);
    expect(response.body.map((m) => m.tipo)).toEqual(['entrada', 'salida']);
  });

  test('GET /alerts solo incluye productos bajo el mínimo (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 2, 3);
    await crearProducto('P-002', 10, 3);

    // Act
    const response = await request(app).get('/alerts');

    // Assert
    expect(response.status).toBe(200);
    expect(response.body).toHaveLength(1);
    expect(response.body[0].sku).toBe('P-001');
  });

  test('GET /health reporta servicio y base de datos (AAA)', async () => {
    // Arrange

    // Act
    const response = await request(app).get('/health');

    // Assert
    expect(response.status).toBe(200);
    expect(response.body.status).toBe('ok');
    expect(response.body.db).toBe('ok');
  });

  test('GET /metrics expone métricas Prometheus (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);

    // Act
    const response = await request(app).get('/metrics');

    // Assert
    expect(response.status).toBe(200);
    expect(response.text).toContain('inventory_products_total 1');
    expect(response.text).toContain('# TYPE http_requests_total counter');
  });
});

describe('Validación adicional de movimientos', () => {
  test('rechaza tipo de movimiento inválido con 400 (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);

    // Act
    const response = await request(app)
      .post('/movements')
      .send({ sku: 'P-001', tipo: 'descuento', cantidad: 1 });

    // Assert
    expect(response.status).toBe(400);
    expect(response.body.error).toMatch(/tipo debe ser/);
  });

  test('rechaza cantidad igual a cero con 400 (AAA)', async () => {
    // Arrange
    await crearProducto('P-001', 10, 3);

    // Act
    const response = await request(app)
      .post('/movements')
      .send({ sku: 'P-001', tipo: 'entrada', cantidad: 0 });

    // Assert
    expect(response.status).toBe(400);
    expect(response.body.error).toMatch(/cantidad debe ser/);
  });
});
