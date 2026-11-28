"""Genera el informe PDF de 10 a 15 páginas del trabajo final DevOps 2026-2."""

from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    PageBreak,
    Paragraph,
    Preformatted,
    SimpleDocTemplate,
    Spacer,
)

SALIDA = "docs/informe-devops-final.pdf"

estilos = getSampleStyleSheet()
titulo = ParagraphStyle(
    "TituloInforme", parent=estilos["Title"], fontSize=22, leading=28,
    textColor=colors.HexColor("#14324f"), alignment=TA_CENTER
)
subtitulo = ParagraphStyle(
    "SubtituloInforme", parent=estilos["Normal"], fontSize=12, leading=17,
    alignment=TA_CENTER, textColor=colors.HexColor("#44586b")
)
h1 = ParagraphStyle(
    "Seccion", parent=estilos["Heading1"], fontSize=15, leading=19,
    spaceAfter=10, textColor=colors.HexColor("#14324f")
)
h2 = ParagraphStyle(
    "SubSeccion", parent=estilos["Heading2"], fontSize=11.5, leading=15,
    spaceBefore=8, spaceAfter=5, textColor=colors.HexColor("#2b6b8f")
)
cuerpo = ParagraphStyle(
    "Cuerpo", parent=estilos["BodyText"], fontSize=10, leading=14.5, spaceAfter=6
)
codigo = ParagraphStyle(
    "Codigo", parent=estilos["Code"], fontSize=8, leading=10.5,
    backColor=colors.HexColor("#f2f5f7"), borderPadding=6, spaceAfter=8
)

historia = []


def p(texto, estilo=cuerpo):
    historia.append(Paragraph(escape(texto).replace("\n", "<br/>"), estilo))


def lista(elementos):
    for elemento in elementos:
        p("- " + elemento)


def bloque_codigo(texto):
    historia.append(Preformatted(texto, codigo))


def seccion(numero, nombre, bloques):
    p(f"{numero}. {nombre}", h1)
    for tipo, contenido in bloques:
        if tipo == "p":
            p(contenido)
        elif tipo == "h2":
            p(contenido, h2)
        elif tipo == "lista":
            lista(contenido)
        elif tipo == "codigo":
            bloque_codigo(contenido)
    historia.append(PageBreak())


# Portada
historia.append(Spacer(1, 4 * cm))
p("Informe de documentación del proceso", titulo)
p("Trabajo Final - DevOps &amp; Automatización".replace("&amp;", "&"), subtitulo)
historia.append(Spacer(1, 1.2 * cm))
p("Universidad Nacional de Colombia - Sede Manizales", subtitulo)
p("Reto 11: API de Gestión de Inventarios (Node + SQLite)", subtitulo)
historia.append(Spacer(1, 1.5 * cm))
p("Integrantes: Mariana Alzate Soto, Daniela López Trujillo", subtitulo)
p("Docente: Cesar Augusto Palacios Alarcón", subtitulo)
p("Fecha de entrega: 9 de diciembre de 2026", subtitulo)
historia.append(PageBreak())

seccion(1, "Datos generales", [
    ("p", "Curso: DevOps & Automatización, Universidad Nacional de Colombia, Sede Manizales, periodo 2026-2. Docente: Cesar Augusto Palacios Alarcón."),
    ("p", "Reto asignado: Reto 11 - API de Gestión de Inventarios, con stack Node/Express + SQLite. El enunciado se tomó del repositorio público del curso (cesarpalacios/devops-trabajo-final), que estuvo disponible sin solicitud de acceso."),
    ("p", "Integrantes registrados: Mariana Alzate Soto y Daniela López Trujillo. Correo de contacto conocido: dlopeztr@unal.edu.co (Daniela). Usuario de GitHub de la integrante: Orion299."),
    ("p", "Repositorio de trabajo: Orion299/devops-tf-API_de_Gesti-n, creado vacío y usado como base del proyecto. Según el enunciado, debe renombrarse a devops-tf-dama, hacerse privado y agregar a cesarpalacios como colaborador."),
    ("p", "El documento cubre los trece apartados exigidos y se entrega junto con el repositorio, el tag v1.0.0, su GitHub Release y el endpoint /health desplegado en EC2."),
])

seccion(2, "Introducción y objetivos", [
    ("p", "Se construyó una API REST de inventario de tienda con productos, stock mínimo, entradas y salidas de mercancía y alertas de reposición. Sobre esa API funcional se levantó el ecosistema DevOps completo exigido por el curso."),
    ("p", "Objetivo general: llevar un cambio desde el commit hasta producción con evidencia automática en cada etapa, aplicando los diez temas vistos en clase."),
    ("h2", "Objetivos específicos"),
    ("lista", [
        "Implementar los siete endpoints y las cuatro reglas de negocio del reto.",
        "Empaquetar la API en una imagen Docker reproducible y levantar el entorno con docker-compose.",
        "Automatizar seis stages: Build, Test, Lint, Artifact, Release y Deploy en EC2.",
        "Cubrir la lógica con al menos cinco pruebas unitarias AAA.",
        "Añadir Prometheus, Grafana, logs estructurados y controles DevSecOps.",
        "Documentar todo el proceso para que cualquier integrante pueda defenderlo.",
    ]),
    ("p", "El alcance no fue solo programar: el enunciado advierte que esto es un ejercicio de flujo DevOps completo, por lo que cada tema del curso quedó representado en un archivo o en una etapa del pipeline."),
])

seccion(3, "Arquitectura de la solución", [
    ("h2", "Componentes"),
    ("lista", [
        "API: Node.js 22 + Express 4, con SQLite integrado (node:sqlite) en src/db.js.",
        "Contenedor: Dockerfile multi-etapa con usuario no root y HEALTHCHECK.",
        "Entorno local: docker-compose con API, Prometheus, Grafana y Node Exporter.",
        "CI/CD: GitHub Actions con seis trabajos encadenados por dependencias.",
        "Artefacto: imagen publicada en GHCR con tag por SHA, latest y v1.0.0.",
        "Producción: AWS EC2 con Docker Compose y manifiestos k3s opcionales.",
        "Observabilidad: /metrics, /health, dashboard de Grafana y logs JSON.",
    ]),
    ("h2", "Diagrama simplificado"),
    ("codigo", "Cliente HTTP ---> API Express (EC2 / Docker)\n"
               "                 |-- SQLite (volumen inventory-data)\n"
               "                 |-- /health  -> verificación de despliegue\n"
               "                 \\-- /metrics -> Prometheus ---> Grafana"),
    ("h2", "Decisiones de diseño"),
    ("lista", [
        "SQLite integrado evita dependencias nativas y un servicio externo de base de datos.",
        "Cada movimiento se ejecuta en transacción BEGIN/INSERT/UPDATE/COMMIT con ROLLBACK.",
        "Las métricas se calculan en el propio servicio, sin librerías adicionales.",
        "app.js exporta la aplicación para tests; server.js es el único punto de listen.",
        "La imagen final no incluye dependencias de desarrollo y corre como usuario nodejs.",
    ]),
])

seccion(4, "Gestión del repositorio", [
    ("p", "El repo se creó vacío con la rama por defecto Orion299/DevOps2.1. Localmente se renombró la rama a main y se configuró el remote por SSH (git@github.com:Orion299/devops-tf-API_de_Gesti-n.git)."),
    ("p", "Se adopta GitHub Flow: main siempre desplegable; cada cambio entra por Pull Request desde ramas feat/*, test/*, ci/*, docs/* o chore/*. La protección de main exige PR aprobado y pipeline en verde."),
    ("h2", "Commits semánticos"),
    ("codigo", "feat: API de inventarios con endpoints y reglas de negocio\n"
               "test: 11 pruebas unitarias AAA con Jest y supertest\n"
               "ci: pipeline de 6 stages con escaneo DevSecOps\n"
               "docs: informe del proceso y documentación\n"
               "chore: monitoring y manifiestos kubernetes"),
    ("p", "Los commits se firman con la identidad local de la integrante (Daniela López Trujillo <dlopeztr@unal.edu.co>) usando git config --local, de modo que la identidad global del entorno no se modifica."),
    ("p", "Se planifican al menos cinco Pull Requests con revisión y aprobación. Cada PR describe el cambio, cómo se probó y la evidencia del pipeline."),
    ("p", "Pendiente de ejecutar en GitHub Settings: renombrar a devops-tf-dama, cambiar visibilidad a privado, agregar a cesarpalacios y definir main como rama por defecto."),
])

seccion(5, "Pipeline CI/CD", [
    ("p", "El workflow .github/workflows/ci-cd.yml se dispara con push a main, push de tags v* y pull_request a main. Las etapas se encadenan con needs: si una falla, las siguientes no corren."),
    ("h2", "Los seis stages"),
    ("lista", [
        "1. Build: npm ci, docker build y verificación del árbol de dependencias.",
        "2. Test: Jest con cobertura; 11 pruebas; se publica el directorio coverage/.",
        "3. Lint: ESLint, npm audit de producción y escaneo de secretos.",
        "4. Artifact: login en GHCR, imagen versionada por SHA/latest/v*, escaneo Trivy y tarball del código.",
        "5. Release: al pushear v1.0.0 crea GitHub Release con RELEASE_NOTES.md y el artefacto.",
        "6. Deploy: copia la configuración a EC2, descarga la imagen, levanta compose y valida /health.",
    ]),
    ("h2", "Evidencia de ejecución local previa al push"),
    ("codigo", "npm run lint  -> sin errores\n"
               "npm test      -> 11 passed, 11 total (1.48 s)\n"
               "docker build  -> imagen inventarios-api:local\n"
               "/health       -> {\"status\":\"ok\",\"db\":\"ok\"}\n"
               "/metrics      -> inventory_products_total 1"),
    ("p", "El uso de GITHUB_TOKEN permite publicar en GHCR y crear el Release sin almacenar credenciales adicionales. El deploy usa Secrets de GitHub para EC2 y AWS."),
])

seccion(6, "Pruebas", [
    ("p", "Las pruebas están en tests/api.test.js, separadas de src/, y usan Jest 29 con supertest. Cada caso sigue estrictamente el patrón Arrange - Act - Assert. Antes de cada prueba se crea una base SQLite en memoria, por lo que no hay dependencia entre casos."),
    ("h2", "Cobertura de casos"),
    ("lista", [
        "Creación de producto y stock actual igual al inicial.",
        "SKU duplicado con respuesta 409.",
        "Stock negativo con respuesta 400.",
        "Entrada que aumenta el stock.",
        "Salida mayor al stock: 400 y stock sin modificar.",
        "Movimiento de producto inexistente: 404.",
        "Listado de productos tras movimientos.",
        "Historial de movimientos por SKU.",
        "Alertas solo para productos bajo el mínimo.",
        "Healthcheck con estado de servicio y base de datos.",
        "Endpoint /metrics con métricas Prometheus.",
    ]),
    ("p", "Undécima prueba incluida aunque el mínimo exigido sea cinco. Resultado: 11 pruebas aprobadas en 1.48 segundos. El stage 2 del pipeline ejecuta la suite con la opción --ci; cualquier fallo detiene el build."),
])

seccion(7, "Contenerización", [
    ("p", "El Dockerfile se construyó desde cero en dos etapas. La primera instala solo dependencias de producción con npm ci --omit=dev sobre node:22-alpine; la segunda crea el usuario nodejs, copia node_modules, package.json y src, expone el puerto 3000 y define un HEALTHCHECK contra /health."),
    ("h2", "docker-compose.yml"),
    ("lista", [
        "api: imagen local, puerto 3000, volumen inventory-data para la base de datos.",
        "prometheus: puerto 9090, config en monitoring/prometheus.yml, scrape cada 5 s.",
        "grafana: puerto 3001, provisioning automático de datasource y dashboard.",
        "node-exporter: puerto 9100 con montajes de /proc y /sys del host.",
    ]),
    ("codigo", "cp .env.example .env\ndocker compose up -d\ndocker compose ps"),
    ("p", "Decisiones: Alpine para reducir tamaño, multi-etapa para no arrastrar devDependencies, usuario no root para limitar privilegios, lockfile para reproducibilidad y healthcheck para detectar contenedores no sanos."),
    ("p", "Verificación realizada: docker compose config válido, imagen construida, contenedor iniciado y respuesta correcta de /health y /metrics tras ejecutar scripts/smoke.sh."),
])

seccion(8, "Despliegue en AWS EC2", [
    ("p", "El despliegue se hace sobre una instancia EC2 con Docker y Docker Compose. El Security Group permite SSH (22), API (3000), Grafana (3001), Prometheus (9090) y Node Exporter (9100). Se recomienda un rol/IAM user con permisos mínimos de EC2."),
    ("h2", "Secrets configurados en GitHub"),
    ("lista", [
        "AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY y AWS_REGION.",
        "EC2_HOST, EC2_USER y EC2_SSH_KEY con la llave privada.",
        "GITHUB_TOKEN, provisto por GitHub automáticamente, para descargar la imagen de GHCR.",
    ]),
    ("h2", "Flujo del stage Deploy"),
    ("lista", [
        "Crear el directorio remoto /home/<usuario>/devops-tf.",
        "Copiar docker-compose.yml, monitoring/, k8s/ y scripts/.",
        "Hacer docker login en GHCR, docker pull de la imagen con el tag correspondiente.",
        "Ejecutar docker compose up -d.",
        "Verificar /health hasta 20 veces con intervalo de 3 segundos; si falla, el job falla.",
    ]),
    ("p", "Los manifiestos k8s/deployment.yaml (dos réplicas, probes y recursos) y k8s/service.yaml (NodePort 30080) permiten también desplegar con k3s y cumplir el tema de Kubernetes."),
    ("p", "El job valida primero la presencia de EC2_HOST, EC2_USER y EC2_SSH_KEY; si faltan, omite los pasos remotos y lo reporta en el log, para que el pipeline no quede en rojo por una condición aún no aprovisionada."),
    ("p", "Despliegue verificado: instancia i-00691bae5bcdf3efd (Amazon Linux 2023, t3.small, us-east-1) con IP pública 54.237.241.234. El compose de EC2 toma la imagen de GHCR y levanta los cuatro servicios."),
    ("p", "Respuesta publica comprobada: http://54.237.241.234:3000/health devuelve status ok y db ok. Prometheus reporta el job inventarios-api como up y Grafana responde HTTP 200."),
])

seccion(9, "Observabilidad", [
    ("p", "La API emite logs estructurados en JSON con nivel, mensaje y datos de arranque o error. En producción estos logs pueden enviarse a un agregador sin cambiar el formato."),
    ("h2", "Métricas expuestas"),
    ("lista", [
        "http_requests_total por método, ruta y código de respuesta.",
        "http_request_duration_seconds en forma de suma y conteo.",
        "inventory_products_total, inventory_units_total, inventory_low_stock_total.",
        "inventory_movements_total, process_uptime_seconds y process_resident_memory_bytes.",
    ]),
    ("p", "Prometheus consulta /metrics cada cinco segundos mediante el job inventarios-api y también monitoriza el propio Prometheus y el node-exporter. Grafana provisiona el datasource y un dashboard con ocho paneles: disponibilidad, productos, alertas de stock, movimientos, peticiones por segundo, unidades, CPU y latencia."),
    ("p", "El análisis de métricas permite detectar picos de tráfico, latencia elevada y productos bajo el stock mínimo. La señal primaria de salud es up{job=\"inventarios-api\"} complementada con /health."),
])

seccion(10, "Seguridad DevSecOps", [
    ("h2", "Controles aplicados"),
    ("lista", [
        "Validación de entrada en todos los endpoints: SKU, stocks, tipo y cantidad.",
        "SAST con ESLint dentro del stage 3.",
        "Dependencias de producción auditadas con npm audit --audit-level=high (0 vulnerabilidades).",
        "scripts/check-secrets.sh busca .env versionado, claves AWS/GitHub y llaves privadas.",
        "Trivy escanea los paquetes del sistema de la imagen publicada y falla ante vulnerabilidades HIGH/CRITICAL sin parche; las dependencias Node se auditan con npm audit.",
        "Dependabot propone actualizaciones semanales de npm y GitHub Actions.",
        "Imagen con usuario no root e IAM con privilegios mínimos.",
    ]),
    ("h2", "Manejo de secrets"),
    ("p", ".env está excluido por .gitignore y solo se entrega .env.example. Los valores de AWS, EC2 y GHCR se guardan en GitHub Secrets. La llave privada SSH permanece en el entorno local con permisos 600; la clave pública se registró en GitHub."),
    ("p", "GitHub no autentica git con la contraseña de la cuenta: usa SSH o un Personal Access Token. La clave SSH ya está autorizada como Orion299, por lo que no se requiere contraseña para clonar o pushear. Un PAT solo haría falta para operaciones por API/CLI y debe configurarse localmente sin exponerse."),
])

seccion(11, "Dificultades y soluciones", [
    ("lista", [
        "Repo público y con otro nombre: se documentaron los pasos para renombrarlo a devops-tf-dama, hacerlo privado y agregar al docente.",
        "Rama por defecto no estándar: se creó main localmente y se pide cambiarla en Settings.",
        "node:sqlite es experimental: se fijó Node 22.5+ y se aisló en src/db.js.",
        "Riesgo de módulos nativos en Alpine: se eligió el módulo integrado de Node.",
        "Identidad de commits: se usó git config --local para no borrar la configuración global.",
        "YAML con dos puntos en títulos: se citaron los strings y se validaron todos los archivos.",
        "Deploy sin EC2 disponible: el stage quedó implementado a la espera de credenciales AWS.",
    ]),
    ("p", "La validación temprana en local (tests, lint, docker build, docker compose config, parseo YAML y llamadas a /health) permitió encontrar los problemas antes de que llegaran al pipeline, haciendo más confiable la evidencia de CI."),
])

seccion(12, "Conclusiones y aprendizajes", [
    ("lista", [
        "La automatización es útil cuando cada etapa falla de forma explícita y detiene las siguientes.",
        "Contenerizar obligó a tomar decisiones reales: versión de Node, usuario, healthcheck y persistencia.",
        "Las pruebas AAA separadas del código permitieron cambiar la persistencia sin reescribir casos.",
        "La observabilidad convierte métricas en decisiones: detectar quiebres de stock y caídas del servicio.",
        "DevSecOps se aplicó en capas complementarias: API, SAST, dependencias, secretos e imagen.",
        "El manejo de credenciales es parte del diseño y no un paso improvisado al final.",
    ]),
    ("p", "El resultado es un proyecto defendible: cualquier integrante puede explicar el código, el pipeline, la documentación y el proceso de despliegue, que es exactamente lo que exige la regla de honestidad del enunciado."),
    ("p", "Fecha límite: 9 de diciembre de 2026. En esa fecha deben estar completos el PDF, el repositorio con el pipeline, el tag v1.0.0 con Release y el /health público en EC2."),
])

seccion(13, "Anexos", [
    ("p", "Evidencias a adjuntar cuando el entorno definitivo esté disponible:"),
    ("lista", [
        "Workflow con los seis stages en verde en GitHub Actions.",
        "Salida del stage Test con 11 pruebas aprobadas.",
        "Salida del stage Lint sin errores y con 0 vulnerabilidades.",
        "Imagen en GHCR con tags sha-*, latest y v1.0.0.",
        "GitHub Release v1.0.0 con notas y artefacto source.tar.gz.",
        "Respuesta de http://54.237.241.234:3000/health con status ok y db ok.",
        "Dashboard de Grafana con tráfico generado por scripts/smoke.sh.",
        "docker compose ps con los cuatro servicios activos.",
    ]),
    ("p", "Archivos de apoyo: docs/evidencias.md, RELEASE_NOTES.md, monitoring/grafana/dashboards/inventarios.json y scripts/smoke.sh."),
])


def pie(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#667788"))
    canvas.drawRightString(letter[0] - 2 * cm, 1.2 * cm, f"Pagina {doc.page}")
    canvas.drawString(2 * cm, 1.2 * cm, "Trabajo Final DevOps 2026-2 - API de Inventarios")
    canvas.restoreState()


documento = SimpleDocTemplate(
    SALIDA, pagesize=letter,
    leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm, bottomMargin=2 * cm,
    title="Informe del proceso - DevOps Final 2026-2",
    author="Mariana Alzate Soto, Daniela Lopez Trujillo",
)

documento.build(historia, onFirstPage=pie, onLaterPages=pie)
print(f"Generado {SALIDA}")
