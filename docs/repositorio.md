# 4. Gestión del repositorio

## Estado y configuración requerida

El repositorio del grupo se creó inicialmente como `Orion299/devops-tf-API_de_Gesti-n` y estaba vacío. El enunciado exige que sea **privado** y se llame **`devops-tf-dama`**, con `cesarpalacios` como collaborator. Estos tres cambios se hacen en GitHub → Settings (la llave SSH solo da acceso a git, no cambia ajustes del repo):

1. Settings → General → Repository name → `devops-tf-dama`.
2. Settings → General → Danger Zone → Change visibility → **Private**.
3. Settings → Collaborators → Add people → `cesarpalacios`.

GitHub redirige la URL anterior a la nueva, por lo que el clon local sigue siendo válido; solo se actualiza `origin` al nuevo nombre.

## Estrategia de branching

Se adopta **GitHub Flow**: `main` siempre desplegable; cada cambio se hace en una rama corta y entra por Pull Request.

- `main` — rama protegida: requiere PR aprobado y pasar el pipeline.
- `feat/*` — nuevas funcionalidades de la API.
- `test/*` — pruebas.
- `ci/*` — pipeline y configuración de CI.
- `docs/*` — documentación e informe.
- `chore/*` — mantenimiento (Docker, monitoring, dependencias).

## Commits semánticos

Formato `tipo: descripción breve en imperativo`. Tipos usados: `feat`, `fix`, `test`, `ci`, `docs`, `chore`, `refactor`, `build`.

Ejemplos reales del proyecto:

```text
feat: API de inventarios con endpoints y reglas de negocio
test: 11 pruebas unitarias AAA con Jest y supertest
ci: pipeline de 6 stages con escaneo DevSecOps
docs: informe del proceso y documentación
```

> Los commits se firman con la identidad local del repo (`Daniela López Trujillo <dlopeztr@unal.edu.co>`) mediante `git config --local`, sin modificar la identidad global del entorno de trabajo.

## Pull Requests

Mínimo 5 PRs con revisión y aprobación entre integrantes. Cada PR debe incluir: qué cambia, cómo se probó (`npm test`, `docker build`) y evidencia del pipeline. La protección de `main` se configura en Settings → Branches → Add branch ruleset.
