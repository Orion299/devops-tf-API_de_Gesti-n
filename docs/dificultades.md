# 11. Dificultades y soluciones

| Dificultad | Solución adoptada |
|---|---|
| El repo creado quedó público y con un nombre distinto al exigido | Documentar los pasos en GitHub Settings para renombrarlo a `devops-tf-dama`, hacerlo privado y agregar a `cesarpalacios`; el clon local se mantiene porque GitHub redirige la URL |
| La rama por defecto del repo era `Orion299/DevOps2.1` | Se creó localmente `main` (`git branch -m main`) y se solicita cambiar la rama por defecto en Settings |
| `node:sqlite` es experimental en Node 22 | Se fijó Node ≥22.5 en `engines` y en el Dockerfile/CI; se aisló el acceso a BD en `src/db.js` para poder sustituirlo si cambia la API |
| Native modules de SQLite podrían complicar Alpine | Se eligió el módulo integrado `node:sqlite`, sin compilación nativa |
| Los commits debían ir a nombre de la integrante sin borrar la identidad global | Se usó `git config --local user.name/user.email` dentro del repo |
| Ciertos titles de YAML con `:` rompían el parseo | Se citaron los strings completos y se validaron todos los YAML con PyYAML |
| El stage de Deploy depende de una EC2 y Secrets aún no configurados | El stage existe y está implementado; queda pendiente aprovisionar la instancia y los Secrets cuando se autorice el acceso AWS |
| Obtener credenciales sin exponerlas | Se registró una clave SSH pública en GitHub (ya autenticada como Orion299); los secrets sensibles se configuran en GitHub Secrets o `~/.aws/credentials` con permisos 600 |

## Lecciones durante la implementación

La validación temprana en local (`npm test`, `npm run lint`, `docker build`, `docker compose config`, parseo YAML y ejecución de `/health`) evitó descubrir errores dentro del pipeline. Ese hábito reduce el tiempo de iteración y hace que la evidencia del CI sea confiable.
