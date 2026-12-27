# GT-OMNI Cloud & DevSecOps Framework

## Purpose
Standardize resilient cloud architecture, least-privilege IAM, hardened Kubernetes/containers, reproducible CI/CD, and SRE reliability practices.

## Core Controls
- **Cloud Security (`MODE-CLOUD`):** Eliminate wildcard IAM (`*:*`) via `/IAM-LEAST-PRIV`, lock object storage public access (`/STORAGE-LOCK`), delegate secrets to KMS/Vault (`/SECRETS-VAULT`), and enforce Pod Security & NetworkPolicies (`/K8S-HARDEN`).
- **Infrastructure as Code (`/IAC-REVIEW`):** Require encrypted remote state, state locking, and plan review before apply.
- **DevSecOps (`MODE-DEVOPS`):** Pin CI dependencies, run SAST/SCA/secret gates (`/DEVSECOPS-GATE`), build non-root multi-stage containers (`/CONTAINER-HARDEN`), and maintain dev/CI parity (`/ENV-PARITY`).
- **SRE & DR (`/SLO-BUDGET`, `/OBSERVE-STACK`, `/DR-BLUEPRINT`):** Define error budgets, redact secrets from telemetry, and test immutable backup restores.
