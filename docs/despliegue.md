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
| `GHCR_TOKEN` | PAT con `read:packages` para descargar la imagen desde EC2 |

> Las llaves se guardan en los Secrets de GitHub o en `~/.aws/credentials` (permisos 600). Nunca se versionan ni se comparten en texto.

## Flujo del stage Deploy

1. `ssh-action` crea `/home/<usuario>/devops-tf`.
2. `scp-action` copia `docker-compose.yml`, `monitoring/`, `k8s/` y `scripts/`.
3. `ssh-action` hace `docker login ghcr.io`, `docker pull <imagen>:<tag>`, `docker compose up -d`.
4. Bucle de verificación de `/health` (20 intentos × 3 s). Si no responde, el job falla.

La URL pública a reportar es `http://<EC2_HOST>:3000/health`.

## Kubernetes (tema 7)

Los manifiestos `k8s/deployment.yaml` (2 réplicas, readiness/liveness en `/health`, recursos y volumen) y `k8s/service.yaml` (NodePort 30080) permiten desplegar con k3s en la misma EC2:

```bash
kubectl apply -f k8s/
curl http://<EC2_HOST>:30080/health
```

El job valida primero la presencia de `EC2_HOST`, `EC2_USER` y `EC2_SSH_KEY`. Si no están configurados, omite los pasos remotos y lo reporta en el log, de modo que el pipeline no quede en rojo por una condición aún no aprovisionada; en cuanto los Secrets existan, el mismo job ejecuta el despliegue real.

**Estado actual:** el pipeline y los manifiestos están listos; la instancia EC2 y sus Secrets se configurarán cuando el propietario de AWS autorice el acceso (pendiente según lo acordado).
