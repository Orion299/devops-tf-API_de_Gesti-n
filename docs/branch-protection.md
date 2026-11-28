# Configuración de protección de `main` y PRs

Pasos que el propietario del repositorio debe ejecutar en GitHub:

1. **Renombrar y privatizar:** Settings → General → Repository name → `devops-tf-dama`; luego *Change visibility* → **Private**.
2. **Colaborador:** Settings → Collaborators → Add people → `cesarpalacios` (permiso *Write*).
3. **Rama por defecto:** Settings → Branches → Default branch → `main`.
4. **Protección:** Settings → Branches → Add branch ruleset; target `main` y activar:
   - Require a pull request before merging (1 aprobación).
   - Require status checks to pass: `1 · Build`, `2 · Test (AAA)`, `3 · Lint + DevSecOps`, `4 · Artifact + escaneo de imagen`.
   - Block force pushes y deletion.
5. **PRs:** abrir los cinco Pull Requests desde las ramas ya publicadas, revisar y aprobar cada uno, y hacer merge en este orden:
   1. `docs/evidencias`
   2. `docs/demo`
   3. `test/validacion-extra`
   4. `chore/codeowners`
   5. `ci/branch-protection`
6. Después del último merge, actualizar el tag `v1.0.0` al commit final si se requiere que el Release quede exactamente sobre `main`.

## Enlaces de creación de PRs

- https://github.com/Orion299/devops-tf-API_de_Gesti-n/pull/new/docs/evidencias
- https://github.com/Orion299/devops-tf-API_de_Gesti-n/pull/new/docs/demo
- https://github.com/Orion299/devops-tf-API_de_Gesti-n/pull/new/test/validacion-extra
- https://github.com/Orion299/devops-tf-API_de_Gesti-n/pull/new/chore/codeowners
- https://github.com/Orion299/devops-tf-API_de_Gesti-n/pull/new/ci/branch-protection
