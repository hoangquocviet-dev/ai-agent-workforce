---
name: Container Security Layer Order Auditor
description: Audits Dockerfile instructions and multi-stage layering patterns for optimal build cache performance and security hardening best practices.
agent: devops-sre
version: 1.0.0
---

# Container Security Layer Order Auditor

## Overview
The **Container Security Layer Order Auditor** skill inspects Dockerfile structures to ensure security-sensitive commands (like non-root user creation, proper caching orders, and pinned base image digests) are correctly implemented.

## Core Capabilities
- **Instruction Ordering Checks**: Detects if non-root user switches occur before dependency installations.
- **Cache Optimization**: Flags volatile instruction placements that bust build caches early.
- **Security Best Practices**: Validates pinning of base images and correct multi-stage handoffs.

## Usage
Run the workflow script to validate Dockerfile contents against DevOps and SRE security rules.
