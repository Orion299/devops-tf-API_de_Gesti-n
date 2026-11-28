# 12. Conclusiones y aprendizajes

1. La automatización completa solo es útil si cada etapa falla de forma explícita: encadenar los seis stages con `needs` permitió que un test o un escaneo detuviera el despliegue.
2. Contenerizar desde cero obligó a decidir versión de Node, usuario de ejecución, healthcheck y persistencia; esas decisiones son las que después se defienden en la demo.
3. Las pruebas AAA separadas del código fuente hicieron posible cambiar la capa de persistencia sin reescribir los casos de negocio.
4. La observabilidad no se limitó a exponer `/metrics`: el dashboard convierte esas métricas en una herramienta para detectar quiebres de stock y caídas del servicio.
5. DevSecOps se aplicó en capas: validación en la API, SAST, dependencias, secretos e imagen. Ningún control sustituye a los demás.
6. El manejo de credenciales es parte del diseño: la clave SSH para git, los Secrets de GitHub para AWS/EC2 y `.env.example` para la configuración local mantienen los valores sensibles fuera del repositorio.
7. El trabajo deja una base defendible: cualquier integrante puede explicar el código, el pipeline, la documentación y el proceso de despliegue.

**Entrega final:** 9 de diciembre de 2026 — PDF, repositorio con pipeline, tag `v1.0.0` con Release y `/health` público en EC2.
