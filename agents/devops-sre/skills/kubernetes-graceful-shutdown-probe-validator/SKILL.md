---
name: kubernetes-graceful-shutdown-probe-validator
description: Audits Kubernetes manifests and application configurations for proper readiness, liveness, startup probes, and termination grace periods to prevent dropped traffic during rolling updates.
agent: devops-sre
version: 1.0.0
---

# Kubernetes Graceful Shutdown & Health Probe Validator

## Overview
This skill analyzes Kubernetes Deployment and Pod specifications to verify that high-availability and zero-downtime deployment standards are met. It ensures health probes are correctly configured and termination grace periods account for connection draining.

## Key Features
- **Probe Validation**: Checks for the existence and health-check type consistency of readiness, liveness, and startup probes.
- **Grace Period Arithmetic**: Validates `terminationGracePeriodSeconds` against application shutdown requirements and pre-stop hook delays.
- **Anti-Pattern Detection**: Flags missing probes, identical liveness/readiness endpoints that cause cascading failures, and zero-second grace periods.

## Usage
Run the workflow validator against your Kubernetes manifest files:
```bash
python3 workflow.py
```
