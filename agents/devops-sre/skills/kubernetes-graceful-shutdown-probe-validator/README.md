# Kubernetes Graceful Shutdown & Health Probe Validator

## Overview
An autonomous engineering skill for the `devops-sre` agent designed to inspect Kubernetes Pod and Deployment specifications. It validates health probe configurations (`readinessProbe`, `livenessProbe`) and ensures proper `terminationGracePeriodSeconds` sizing along with lifecycle pre-stop hooks to prevent zero-downtime deployment dropouts.

## How It Works
1. Parses Kubernetes YAML manifests for probe presence and lifecycle hooks.
2. Computes and checks shutdown timeout buffers against industry best practices.
3. Emits structural validation warnings and errors with precise remediation steps.

## Executing Workflow
```bash
python3 workflow.py
```
