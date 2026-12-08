# Kubernetes Deployment with Minikube — DevOps Assignment

**Student Name:** Bharat Nage  
**GitHub Repository:** https://github.com/bn9127/Kubernetes_DevOps_Assignment  

## Architecture
- **Frontend (`express-frontend`):** Node.js + Express app running on port `3000` (2 replicas), exposed externally via Kubernetes `NodePort` Service (`30080`).
- **Backend (`flask-backend`):** Python Flask REST API running on port `5000` (2 replicas), exposed internally via Kubernetes `ClusterIP` Service (`flask-backend-service:5000`).

## Quick Start Commands (Minikube)
```bash
# 1. Start Minikube cluster
minikube start --driver=docker

# 2. Point local Docker CLI to Minikube's Docker daemon
# Windows PowerShell:
& minikube -p minikube docker-env --shell powershell | Invoke-Expression
# Linux / macOS / Git Bash:
# eval $(minikube docker-env)

# 3. Build Docker images directly inside Minikube
docker build -t flask-backend:v1 ./backend
docker build -t express-frontend:v1 ./frontend

# 4. Apply Kubernetes Deployments and Services
kubectl apply -f k8s/backend-deployment.yaml
kubectl apply -f k8s/backend-service.yaml
kubectl apply -f k8s/frontend-deployment.yaml
kubectl apply -f k8s/frontend-service.yaml

# 5. Verify Pods, Deployments, and Services
kubectl get all
kubectl get pods -o wide
kubectl get svc

# 6. Access the Frontend in Browser
minikube service express-frontend-service
```
