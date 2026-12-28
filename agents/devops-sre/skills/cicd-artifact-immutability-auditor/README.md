# CI/CD Artifact Immutability Auditor

An engineering utility designed for DevOps and SRE teams to audit pipeline specifications for mutable container tags and unpinned references.

## Features
- Scans CI/CD manifests for unpinned or mutable tags (`latest`, floating minor/major tags).
- Enforces cryptographic digest pinning (`@sha256:...`).
- Zero third-party dependencies (pure Python 3 standard library).

## Execution
```bash
python workflow.py
```
