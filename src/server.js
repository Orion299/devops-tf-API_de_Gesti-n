const { createApp } = require('./app');

const port = Number(process.env.PORT || 3000);
const app = createApp();

app.listen(port, '0.0.0.0', () => {
  console.log(JSON.stringify({
    level: 'info',
    message: 'API de inventarios escuchando',
    port,
    version: process.env.APP_VERSION || '1.0.0'
  }));
});
