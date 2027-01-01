# Senior DevOps & GitOps Microservices Platform

A portfolio project demonstrating how to build, containerize, scan, and deploy a small microservices application using Kubernetes and GitOps. The repository combines infrastructure provisioning, configuration automation, CI/CD pipelines, container security scanning, and declarative Kubernetes delivery.

![Kubernetes](https://img.shields.io/badge/Kubernetes-Minikube-326CE5?logo=kubernetes&logoColor=white)
![GitOps](https://img.shields.io/badge/GitOps-Argo_CD-EF7B4D?logo=argo&logoColor=white)
![IaC](https://img.shields.io/badge/IaC-Terraform-7B42BC?logo=terraform&logoColor=white)
![CI](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white)

## Project overview

The application consists of two independent Python services:

- **product-service** — exposes a small in-memory product catalogue.
- **order-service** — creates a sample order by requesting product details from `product-service` over HTTP.

Both services expose a `/health` endpoint. The application is packaged as Docker images and can be run locally with Docker Compose or deployed to Kubernetes using the manifests in this repository.

The platform demonstrates these operational workflows:

1. Ansible checks Docker and bootstraps a local Minikube cluster.
2. Terraform creates the Kubernetes namespaces and installs Argo CD through its Helm provider.
3. Docker builds the service images using multi-stage Dockerfiles.
4. GitHub Actions builds and scans the images, publishes them to GitHub Container Registry (GHCR), and updates the development Kustomize overlay with the commit SHA.
5. Argo CD monitors the Git repository and reconciles the Kubernetes cluster with the manifests stored in Git.

## Architecture

```text
                      Developer
                          |
                          | git push (main)
                          v
                 GitHub Actions CI
                 /       |        \
                /        |         \
          Docker build  Trivy     Publish images
                \        |         /       
                 \       |        /        
                  GitHub Container Registry
                          |
                  Update Kustomize overlay
                          |
                    Git repository
                          |
                     Argo CD (GitOps)
                          |
                    Kubernetes cluster
                    /               \
             product-service     order-service
                    ^               |
                    |<---- HTTP ----|
```

### Application endpoints

| Service | Kubernetes service port | Endpoint | Purpose |
|---|---:|---|---|
| `product-service` | `8000` | `GET /products` | List products |
| `product-service` | `8000` | `GET /products/{product_id}` | Retrieve a product |
| `order-service` | `8001` | `POST /orders/{product_id}?quantity=1` | Create a sample order |
| Both services | — | `GET /health` | Health check |

The order service uses the `PRODUCT_SERVICE_URL` environment variable to locate the product service. In Kubernetes, it is configured to use the internal service DNS name `http://product-service:8000`.

## Technology stack

| Area | Technology | Role in this project |
|---|---|---|
| Application | Python 3.12 | Microservice implementation |
| API framework | FastAPI | REST API endpoints |
| HTTP client | HTTPX | Service-to-service HTTP requests |
| Containerization | Docker | Multi-stage image builds |
| Local orchestration | Docker Compose | Local multi-container execution |
| Container orchestration | Kubernetes / Minikube | Workload deployment and management |
| Infrastructure as Code | Terraform | Kubernetes namespaces and Argo CD Helm release |
| Configuration automation | Ansible | Local Minikube bootstrap and prerequisite checks |
| Kubernetes configuration | Kustomize | Base manifests and development overlay |
| GitOps | Argo CD | Continuous reconciliation of the cluster state |
| CI/CD | GitHub Actions | Image build, scan, publication, and manifest update |
| Alternative CI/CD | Jenkins | Declarative pipeline for build, scan, and push |
| Image security | Trivy | Container vulnerability scanning |
| Registry | GitHub Container Registry | Container image storage |

## Repository structure

```text
senior-devops-gitops/
├── .github/
│   └── workflows/
│       └── ci-gitops.yml       # GitHub Actions CI and GitOps update
├── ansible/
│   ├── inventory.ini
│   └── setup-minikube.yml      # Local Minikube bootstrap
├── jenkins/
│   └── Jenkinsfile             # Alternative Jenkins pipeline
├── k8s/
│   ├── argocd/
│   │   └── application.yaml    # Argo CD Application resource
│   ├── base/
│   │   ├── kustomization.yaml
│   │   ├── order-deploy.yaml
│   │   ├── order-svc.yaml
│   │   ├── product-deploy.yaml
│   │   └── product-svc.yaml
│   └── overlays/
│       └── dev/
│           └── kustomization.yaml
├── services/
│   ├── order-service/
│   │   ├── app/
│   │   │   └── main.py
│   │   ├── Dockerfile
│   │   └── requirements.txt
│   └── product-service/
│       ├── app/
│       │   └── main.py
│       ├── Dockerfile
│       └── requirements.txt
├── terraform/
│   ├── main.tf
│   ├── outputs.tf
│   └── variables.tf
├── docker-compose.yml
└── README.md
```

## Prerequisites

For the complete local Kubernetes workflow, install:

- Git
- Docker Engine
- Docker Compose plugin
- Minikube
- kubectl
- Ansible
- Terraform (version `1.5.0` or newer)

The GitHub Actions workflow additionally requires a GitHub repository with GitHub Actions and GHCR package permissions enabled. The Jenkins pipeline requires a configured Jenkins agent with Docker and Trivy installed, plus a Jenkins credential named `ghcr-creds` containing GHCR credentials.

## Run locally with Docker Compose

From the repository root, build and start both services:

```bash
docker compose up --build
```

Check the services:

```bash
curl http://localhost:8000/health
curl http://localhost:8000/products
curl http://localhost:8001/health
```

Create a sample order:

```bash
curl -X POST "http://localhost:8001/orders/1?quantity=2"
```

Stop the containers:

```bash
docker compose down
```

## Provision the local Kubernetes environment

### 1. Bootstrap Minikube with Ansible

Ensure Docker is running, then execute:

```bash
ansible-playbook -i ansible/inventory.ini ansible/setup-minikube.yml
```

The playbook checks Docker, checks whether Minikube is already running, starts it with the configured CPU and memory values when needed, and enables the Metrics Server add-on.

### 2. Provision namespaces and install Argo CD with Terraform

Initialize Terraform:

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

The configuration creates the `argocd` and `dev-apps` namespaces and installs Argo CD using the official `argo-cd` Helm chart via the Terraform Helm provider.

Return to the repository root when finished:

```bash
cd ..
```

### 3. Deploy the Argo CD Application

Apply the Argo CD Application manifest:

```bash
kubectl apply -f k8s/argocd/application.yaml
```

The Application points to `k8s/overlays/dev` on the `main` branch and deploys to the `dev-apps` namespace. Automated sync, pruning, and self-healing are enabled in the manifest.

Check the application and workloads:

```bash
kubectl get applications -n argocd
kubectl get deployments,pods,services -n dev-apps
```

> **Before deploying:** update the `repoURL` in `k8s/argocd/application.yaml` if the repository is hosted under a different GitHub account or repository name. Ensure the image references in the Kustomize overlay point to images available in GHCR and that the cluster can pull them.

## CI/CD and GitOps workflow

### GitHub Actions

The workflow at `.github/workflows/ci-gitops.yml` runs on pushes to `main` that change files under `services/**` or `.github/workflows/**`.

For each service, the pipeline:

1. Builds a Docker image tagged with the full Git commit SHA.
2. Runs a Trivy scan for `CRITICAL` vulnerabilities, ignoring unfixed findings.
3. Pushes the SHA-tagged image and the `latest` tag to GHCR.

After both service jobs complete, a second job updates the image tags in `k8s/overlays/dev/kustomization.yaml` to the current commit SHA and pushes the manifest change to `main`. Argo CD then detects the Git change and reconciles the deployment.

**Security-scan behavior:** the current GitHub Actions Trivy step uses `exit-code: '0'`. It reports matching critical findings but does not fail the workflow on those findings. The Jenkins pipeline, in contrast, uses `--exit-code 1` and fails its scan stage when matching critical vulnerabilities are found.

### Jenkins alternative

`jenkins/Jenkinsfile` defines an alternative pipeline that builds both images, scans them with Trivy, and pushes them to GHCR when the branch is `main`. It expects a Jenkins credential with ID `ghcr-creds`. This pipeline is provided as an alternative implementation and is not invoked by the GitHub Actions workflow.

## Security and Kubernetes configuration

The repository includes the following controls and operational settings:

- Multi-stage Docker builds separate dependency installation from the runtime image.
- Both Dockerfiles create and use a non-root application account (`UID 1000`).
- Kubernetes pod security contexts specify `runAsNonRoot: true` and `runAsUser: 1000`.
- Deployments define CPU and memory requests and limits.
- Liveness and readiness probes call each service's `/health` endpoint.
- Trivy scans container images in the CI pipelines.
- Argo CD automated sync and self-healing help keep the cluster aligned with Git.

These controls are a practical baseline for a lab/portfolio environment, not a claim of production security certification. The product catalogue is in-memory sample data, and this repository does not currently include persistent application storage, an ingress configuration, or a production secrets-management solution.

## Project scope and learning outcomes

This project is intended to demonstrate hands-on work with:

- Infrastructure as Code and Kubernetes resource provisioning.
- Configuration automation for a local Kubernetes environment.
- Docker image creation and container hardening basics.
- Kubernetes Deployments, Services, probes, and resource constraints.
- CI automation, container vulnerability scanning, and registry publishing.
- Kustomize overlays and GitOps-based continuous delivery with Argo CD.
- Service-to-service communication in a small microservices architecture.

## Author

**Hamid Elharouachi**

GitHub: [@hamid2010](https://github.com/hamid2010)

---

*Built as a hands-on DevOps, DevSecOps, and GitOps portfolio project.*