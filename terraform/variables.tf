variable "kubeconfig_path" {
  description = "Percorso del file kubeconfig locale"
  type        = string
  default     = "~/.kube/config"
}

variable "argocd_version" {
  description = "Versione del chart Helm di ArgoCD"
  type        = string
  default     = "7.6.12"
}