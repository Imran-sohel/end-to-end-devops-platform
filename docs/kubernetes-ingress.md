# Kubernetes Ingress with Traefik

## 1. Overview

Implemented Kubernetes Ingress using Traefik as the Ingress Controller to route external HTTP traffic to the Flask application running inside Kubernetes.

## 2. Architecture

User → Traefik NodePort → Ingress Rule → Kubernetes Service → Application Pods

## 3. Technologies Used

- Kubernetes
- Traefik Ingress Controller
- Helm
- Docker
- GitHub Container Registry (GHCR)
- Flask

## 4. Implementation

### Step 1: Install Traefik using Helm

```bash
helm repo add traefik https://traefik.github.io/charts
helm repo update

helm install traefik traefik/traefik \
  --namespace traefik \
  --create-namespace
```

### Step 2: Deploy the application

```bash
kubectl create deployment devops-demo \
  --image=ghcr.io/imran-sohel/end-to-end-devops-platform:latest \
  --replicas=2
```

### Step 3: Create the Kubernetes Service

```bash
kubectl expose deployment devops-demo \
  --name=devops-demo-service \
  --port=5000 \
  --target-port=5000 \
  --type=ClusterIP
```

### Step 4: Configure Ingress

Created `devops-ingress.yaml` with the following configuration:

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: devops-demo-ingress
spec:
  ingressClassName: traefik
  rules:
    - host: devops-demo.local
      http:
        paths:
          - path: /
            pathType: Prefix
            backend:
              service:
                name: devops-demo-service
                port:
                  number: 5000
```

Apply the configuration:

```bash
kubectl apply -f devops-ingress.yaml
```

## 5. Validation

Verified the Ingress configuration:

```bash
kubectl describe ingress devops-demo-ingress
```

Tested application routing through Traefik:

```bash
curl -H "Host: devops-demo.local" http://localhost:32609/
```

Successful response:

```json
{
  "application": "DevOps Demo Application",
  "status": "Running",
  "version": "1.0"
}
```

## 6. Outcome

- Installed Traefik using Helm.
- Deployed two Flask application replicas.
- Created a ClusterIP Service.
- Configured host-based Kubernetes Ingress routing.
- Successfully accessed the Flask application through Traefik.

## 7. Production Considerations

For production deployment, additional configuration is required:

- DNS configuration.
- HTTPS/TLS certificates.
- Secure secrets management.
- Authentication and access controls.
- Resource requests and limits.
- Monitoring and logging.