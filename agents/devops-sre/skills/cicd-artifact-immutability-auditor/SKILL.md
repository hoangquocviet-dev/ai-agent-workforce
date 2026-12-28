---
name: cicd-artifact-immutability-auditor
description: Audits CI/CD pipeline definitions for mutable artifact tags (like latest or rolling branch tags) and verifies cryptographic content-addressability.
agent: devops-sre
version: 1.0.0
---

# CI/CD Artifact Immutability Auditor

## Overview
Detects mutable container image tags (e.g., `latest`, `staging`, `v1`) and unpinned dependency references within CI/CD pipeline configurations. Enforces content-addressable digests (`@sha256:...`) to prevent supply chain tampering.

## Usage Rules
- Always pin base container images and artifacts by exact cryptographic digest.
- Avoid mutable tags (`latest`, `master`, `main`) in production deployment stages.
- Run this skill during pull request validation for pipeline definitions.
