🚀 Senior DevOps & GitOps Microservices Platform

An end-to-end DevOps, DevSecOps and GitOps platform integrating infrastructure provisioning, configuration management, containerization, security scanning and automated CI/CD deployment on Kubernetes through ArgoCD.

!Kubernetes !GitOps !IaC !Automation !CI !Security !Docker !Python !FastAPI

📌 Project Overview

This project demonstrates a complete DevOps and GitOps workflow built around a containerized microservices architecture.

The platform integrates:

Infrastructure as Code: Terraform and Helm.
Configuration Management: Ansible.
Containerization: Docker with multi-stage builds.
Orchestration: Kubernetes (Minikube).
CI/CD: GitHub Actions and Jenkins.
DevSecOps: Trivy vulnerability scanning.
GitOps: ArgoCD and Kustomize.
Microservices: Python 3.12, FastAPI and HTTPX.

The goal is to automate the entire application lifecycle, from infrastructure provisioning to secure application deployment and continuous synchronization with Kubernetes.

🏗️ System Architecture

The architecture follows a modular approach, separating infrastructure provisioning, CI/CD automation, application services and GitOps deployment.

!System Architecture

End-to-end architecture of the DevOps and GitOps platform.

Architecture workflow
Infrastructure provisioning: Terraform and Helm prepare the Kubernetes environment and required namespaces.
Configuration management: Ansible automates prerequisites and Minikube configuration.
Application containerization: Docker builds optimized images for the microservices.
Continuous Integration: GitHub Actions executes build, security scanning and image publishing.
Security validation: Trivy scans container images for vulnerabilities.
GitOps deployment: Kustomize updates the deployment manifests with the new Git SHA.
Continuous delivery: ArgoCD detects repository changes and synchronizes the desired state with Kubernetes.
🧰 Technology Stack & Architectural Decisions
Area	Technology	Purpose
Application	Python 3.12	Microservices development
API Framework	FastAPI	REST API implementation
HTTP Client	HTTPX	Inter-service communication
Containers	Docker	Multi-stage container builds
Orchestration	Kubernetes / Minikube	Container orchestration
Infrastructure	Terraform	Infrastructure provisioning
Configuration	Ansible	Automated configuration
Package Management	Helm	Kubernetes application installation
CI/CD	GitHub Actions	Automated pipelines
CI/CD Alternative	Jenkins	Self-hosted pipeline
Security	Trivy	Vulnerability scanning
GitOps	ArgoCD	Continuous deployment
Configuration	Kustomize	Kubernetes manifests management
Key architectural decisions

1. Microservices architecture

Two independent services communicate through internal Kubernetes DNS:

order-service – Port 8001.
product-service – Port 8000.

Both expose a /health endpoint for health checks and readiness probes.

2. Secure containerization

Docker multi-stage builds.
Minimal Python images.
Non-root execution (UID 1000).
Reduced container attack surface.

3. DevSecOps integration

Trivy performs automated vulnerability scanning during the CI pipeline, identifying critical vulnerabilities before image publication.

4. GitOps deployment

ArgoCD continuously monitors the Git repository and reconciles the Kubernetes cluster with the declared configuration.

Kustomize manages environment-specific overlays, while ArgoCD uses automated synchronization and self-healing.

🔄 CI/CD Pipeline
GitHub Actions

The primary CI/CD workflow implements the following stages:

Build Docker images.
Scan images using Trivy.
Push validated images to GitHub Container Registry (GHCR).
Update Kubernetes manifests with the new Git SHA.
Trigger GitOps synchronization through ArgoCD.
Jenkins (Alternative Pipeline)

A self-hosted Jenkins pipeline is also available as an alternative CI/CD implementation.

It covers:

Automated build.
Trivy security scanning.
Image publishing to GHCR.
🔐 Security & DevSecOps

Security is integrated throughout the application lifecycle.

Security Measure	Implementation
Container hardening	Multi-stage Docker builds
Least privilege	Non-root container user
Vulnerability scanning	Trivy
CI/CD security gate	Automated image scanning
Kubernetes health	Health and readiness probes
GitOps consistency	ArgoCD self-healing
☸️ Infrastructure Provisioning

Infrastructure automation is divided into two main components.

Ansible

Ansible handles:

Docker prerequisites verification.
Idempotent Minikube installation and configuration.
Metrics Server installation and enablement.
Terraform & Helm

Terraform provisions the Kubernetes namespaces:

argocd
dev-apps

Helm installs ArgoCD using its official chart.

📂 Repository Structure
text
senior-devops-gitops/
│
├── .github/
│   └── workflows/
│       └── ci-gitops.yml
│
├── ci-gitops.yml
│
├── ansible/
│   ├── inventory.ini
│   ├── setup-minikube.yml
│   └── playbook.yml
│
├── jenkins/
│   └── Jenkinsfile
│
├── k8s/
│   ├── argocd/
│   │   └── application.yaml
│   │
│   ├── base/
│   │   ├── kustomization.yaml
│   │   ├── order-deploy.yaml
│   │   ├── order-svc.yaml
│   │   ├── product-deploy.yaml
│   │   └── product-svc.yaml
│   │
│   └── overlays/
│       └── dev/
│           └── kustomization.yaml
│
├── services/
│   ├── order-service/
│   │   ├── main.py
│   │   └── Dockerfile
│   │
│   └── product-service/
│       ├── main.py
│       └── Dockerfile
│
├── terraform/
│   ├── main.tf
│   ├── providers.tf
│   ├── outputs.tf
│   └── variables.tf
│
├── docker-compose.yml
│
└── README.md

🚀 Getting Started
Prerequisites
Docker
Kubernetes / Minikube
kubectl
Terraform
Helm
Ansible
Git
Local execution with Docker Compose

For a quick local execution without Kubernetes:

bash
docker compose up --build

Kubernetes deployment

The infrastructure and application deployment are managed through the Ansible, Terraform, Helm and GitOps workflows described above.

🎯 Project Objectives

This project demonstrates practical experience with:

Infrastructure as Code.
Configuration Management.
Containerization and Kubernetes.
CI/CD pipeline automation.
DevSecOps and vulnerability management.
GitOps principles.
Declarative Kubernetes deployments.
Microservices architecture.
Infrastructure and application automation.
👨‍💻 Author

Hamid El Hailarouchi

Senior DevOps & GitOps Microservices Platform