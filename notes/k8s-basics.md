# Kubernetes Basics

- `kubectl get pods -A` — list pods across all namespaces
- `kubectl logs -f deploy/api --tail=100` — stream deployment logs
- Always set `requests` and `limits` for CPU and memory on containers.
