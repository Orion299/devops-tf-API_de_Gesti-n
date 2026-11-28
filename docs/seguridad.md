# 10. Seguridad DevSecOps

## Controles implementados

| Control | Dónde | Qué detecta |
|---|---|---|
| Validación de entrada | `src/app.js` | SKU inválido, stocks negativos, tipo de movimiento, cantidad no positiva, JSON malformado |
| Reglas de negocio | `src/app.js` + tests | Salidas que dejan stock negativo, duplicados, productos inexistentes |
| SAST estático | ESLint en stage 3 | Código peligroso, variables no usadas, errores comunes |
| Análisis de dependencias | `npm audit --omit=dev --audit-level=high` | Vulnerabilidades conocidas en dependencias de producción (resultado: 0) |
| Escaneo de secretos | `scripts/check-secrets.sh` | `.env` versionado, claves AWS/GitHub, llaves privadas |
| Escaneo de imagen | Trivy en stage 4 | Vulnerabilidades HIGH/CRITICAL en paquetes del sistema de la imagen publicada; las dependencias Node se cubren con `npm audit` |
| Dependabot | `.github/dependabot.yml` | Actualizaciones semanales de npm y GitHub Actions |
| Menor privilegio | Dockerfile y AWS | Usuario no root; IAM con permisos mínimos; Secrets en GitHub |

## Manejo de secrets

- `.env` está en `.gitignore` y se entrega solo `.env.example`.
- Los valores de AWS, EC2 y GHCR viven en GitHub Secrets, nunca en el código.
- La llave privada SSH (`~/.ssh/id_ed25519`) queda en el entorno local con permisos `600`; la clave pública se registró en GitHub para clonar y pushear.
- El token de GitHub se usa solo dentro del runner para publicar en GHCR y crear el Release.

## Importante sobre la autenticación

GitHub no usa la contraseña de la cuenta para operaciones git: se autentica con **SSH** (clave pública registrada en el perfil) o con un **Personal Access Token**. Con la clave SSH ya no se requiere contraseña; un PAT solo sería necesario para operaciones vía API/CLI (por ejemplo crear PRs desde `gh`). Si se genera, debe ser *fine-grained*, limitado al repo y configurado localmente sin pegarlo en el chat.
