# 8. Despliegue en AWS EC2

## Preparación (a cargo del propietario de la cuenta AWS)

1. Crear una instancia EC2 (Amazon Linux 2023 o Ubuntu 24.04), `t3.small` o superior, con Docker y Docker Compose instalados.
2. Security Group: inbound `22` (SSH), `80` o `3000` (API), `3001` (Grafana), `9090` (Prometheus), `9100` (Node Exporter).
3. Crear un IAM user/role con permisos mínimos de EC2 y un par de llaves SSH para el despliegue.
4. Registrar en GitHub → Settings → Secrets and variables → Actions:

| Secret | Descripción |
|---|---|
| `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, `AWS_REGION` | Credenciales con permisos EC2 |
| `EC2_HOST` | IP pública o DNS de la instancia |
| `EC2_USER` | `ec2-user` (Amazon Linux) o `ubuntu` |
| `EC2_SSH_KEY` | Contenido de la llave privada (PEM) |
| `GITHUB_TOKEN` | Lo provee GitHub automáticamente para descargar la imagen de GHCR |

> Las llaves se guardan en los Secrets de GitHub o en `~/.aws/credentials` (permisos 600). Nunca se versionan ni se comparten en texto.

## Flujo del stage Deploy

1. `ssh-action` crea `/home/<usuario>/devops-tf`.
2. `scp-action` copia `docker-compose.yml`, `monitoring/`, `k8s/` y `scripts/`.
3. `ssh-action` hace `docker login ghcr.io`, `docker pull <imagen>:<tag>`, `docker compose up -d`.
4. Bucle de verificación de `/health` (20 intentos × 3 s). Si no responde, el job falla.

La URL pública desplegada es `http://54.237.241.234:3000/health` (instancia `i-00691bae5bcdf3efd`, Amazon Linux 2023 en `us-east-1`, tipo `t3.small`). En EC2 se usa `docker-compose.ec2.yml`, que toma la imagen publicada en GHCR en lugar de compilar localmente.

## Kubernetes (tema 7)

Los manifiestos `k8s/deployment.yaml` (2 réplicas, readiness/liveness en `/health`, recursos y volumen) y `k8s/service.yaml` (NodePort 30080) permiten desplegar con k3s en la misma EC2:

```bash
kubectl apply -f k8s/
curl http://<EC2_HOST>:30080/health
```

El job valida primero la presencia de `EC2_HOST`, `EC2_USER` y `EC2_SSH_KEY`. Si no están configurados, omite los pasos remotos y lo reporta en el log, de modo que el pipeline no quede en rojo por una condición aún no aprovisionada; en cuanto los Secrets existan, el mismo job ejecuta el despliegue real.

**Estado actual:** instancia creada y verificada. Los cuatro contenedores están activos y `/health` responde públicamente con `status: ok` y `db: ok`. Para que el pipeline pueda redesplegar por sí solo, faltan tres Secrets en GitHub: `EC2_HOST=54.237.241.234`, `EC2_USER=ec2-user` y `EC2_SSH_KEY` (contenido del PEM, sin compartirlo en el chat).
