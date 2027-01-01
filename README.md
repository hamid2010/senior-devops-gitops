# 🚀 Senior DevOps & GitOps Microservices Platform

![Kubernetes](https://img.shields.io/badge/Kubernetes-Minikube-326CE5?logo=kubernetes&logoColor=white)
![ArgoCD](https://img.shields.io/badge/GitOps-ArgoCD-EF7B4D?logo=argo&logoColor=white)
![Terraform](https://img.shields.io/badge/IaC-Terraform-7B42BC?logo=terraform&logoColor=white)
![Ansible](https://img.shields.io/badge/Automation-Ansible-EE0000?logo=ansible&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI-GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![Jenkins](https://img.shields.io/badge/CI-Jenkins-D24939?logo=jenkins&logoColor=white)
![Trivy](https://img.shields.io/badge/Security-Trivy-1904DA?logo=aquasecurity&logoColor=white)
![Docker](https://img.shields.io/badge/Container-Docker-2496ED?logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/Python-FastAPI-009688?logo=fastapi&logoColor=white)

Progetto end-to-end di **DevOps, DevSecOps e GitOps** che integra provisioning dell'infrastruttura, gestione della configurazione, containerizzazione sicura, scansione delle vulnerabilità, pipeline CI/CD (sia cloud-native che self-hosted) e deploy automatico su **Kubernetes** tramite **ArgoCD**.

---

## 🏗️ Architettura del Sistema

```mermaid
flowchart LR
    subgraph Dev [Sviluppo & Codice]
        A[Developer] -->|git push main| B[GitHub Repository]
    end

    subgraph CI [CI & DevSecOps]
        B --> C{GitHub Actions / Jenkins}
        C -->|1. Build Multi-stage| D[Docker Images]
        D -->|2. Vulnerability Scan| E[Trivy Security Scan]
        E -->|3. Push Image| F[GHCR Container Registry]
        E -->|4. Update Image Tag| G[k8s/overlays/dev/kustomization.yaml]
        G -->|git commit & push| B
    end

    subgraph IaC [Provisioning & Config]
        H[Ansible] -->|Bootstrap Cluster| I[Minikube / Kubernetes]
        J[Terraform + Helm] -->|Namespaces & ArgoCD| I
    end

    subgraph CD [GitOps & Runtime]
        B -->|Watch Repo| K[ArgoCD]
        K -->|Auto Sync & Self-Heal| L[Namespace: dev-apps]
        F -->|Image Pull| L
        subgraph Services [Microservizi FastAPI]
            M[order-service :8001] -->|HTTP DNS Interno| N[product-service :8000]
        end
        L --> Services
    end
```

---

## 🧩 Stack Tecnologico & Scelte Architetturali
Area,Tecnologia,Ruolo nel Progetto
Microservizi,"Python 3.12, FastAPI, httpx",Due servizi disaccoppiati (order-service interroga product-service via DNS interno K8s) con endpoint /health per liveness e readiness probes.
Container,Docker (Multi-stage),Immagini minimali python:3.12-slim eseguite con utente non-root (uid 1000) per ridurre la superficie d'attacco.
Security (DevSecOps),Trivy,Scansione automatica delle immagini Docker in pipeline per rilevare vulnerabilità CRITICAL.
CI Cloud-Native,GitHub Actions,"Matrix build dei microservizi, scan Trivy, push su ghcr.io e commit automatico del nuovo tag Git SHA in Kustomize."
CI Self-Hosted,Jenkins,"Jenkinsfile declarativo alternativo con build, scan Trivy e push su registry tramite credenziali sicure."
Configuration Mgmt,Ansible,"Verifica prerequisiti Docker, avvio idempotente di Minikube e abilitazione di metrics-server."
IaC,Terraform & Helm,"Provisioning dichiarativo dei namespace (argocd, dev-apps) e installazione di ArgoCD tramite Helm chart ufficiale."
GitOps / CD,"Kubernetes, Kustomize, ArgoCD","Separazione base/overlays, sync automatico con prune: true e selfHeal: true."

senior-devops-gitops/
├── .github/workflows/
│   └── ci-gitops.yml              # Pipeline GitHub Actions (Build, Trivy, Push, GitOps update)
├── ansible/
│   ├── inventory.ini              # Inventory locale
│   └── setup-minikube.yml         # Playbook di bootstrap Minikube
├── jenkins/
│   └── Jenkinsfile                # Pipeline CI alternativa per Jenkins
├── k8s/
│   ├── argocd/
│   │   └── application.yaml       # Manifest ArgoCD Application (GitOps)
│   ├── base/
│   │   ├── kustomization.yaml
│   │   ├── order-deploy.yaml
│   │   ├── order-svc.yaml
│   │   ├── product-deploy.yaml
│   │   └── product-svc.yaml
│   └── overlays/dev/
│       └── kustomization.yaml     # Overlay ambiente dev (aggiornato dalla CI)
├── services/
│   ├── order-service/             # Microservizio Ordini (porta 8001)
│   └── product-service/           # Microservizio Prodotti (porta 8000)
├── terraform/
│   ├── main.tf                    # Provider K8s/Helm, namespaces e release ArgoCD
│   ├── outputs.tf
│   └── variables.tf
├── docker-compose.yml             # Avvio locale rapido senza Kubernetes
└── README.md