---
name: Container Rootless Privilege Escalation Auditor
description: Audits Dockerfiles and container configurations for root user execution, undropped dangerous Linux capabilities, and missing security contexts.
agent: devops-sre
version: 1.0.0
---

# Container Rootless Privilege Escalation Auditor

## Overview
This skill analyzes container build definitions and runtime configs to ensure they adhere to least-privilege security standards. It detects root execution (`USER root` or missing `USER`), insecure capability additions, and lack of read-only root filesystems.

## Capabilities
- **Root User Detection**: Flags containers running with UID 0.
- **Capability Audit**: Identifies dangerous Linux capabilities (e.g., `CAP_SYS_ADMIN`, `CAP_NET_RAW`) in container definitions.
- **Remediation Advice**: Generates actionable hardening steps.
