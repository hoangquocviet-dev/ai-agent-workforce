---
name: cicd-pipeline-stage-bottleneck-analyzer
description: Audits CI/CD pipeline execution definitions and logs to identify critical path bottlenecks, stage duration anomalies, and concurrency waste.
agent: devops-sre
version: 1.0.0
---

# CI/CD Pipeline Stage Bottleneck Analyzer

This skill analyzes CI/CD pipeline configuration files or execution history payloads to pinpoint critical execution bottlenecks, sequential stages that can be parallelized, and duration outliers.

## Capabilities
- Computes critical path duration and theoretical minimum runtime.
- Flags stages exceeding configured duration thresholds.
- Identifies serialization inefficiencies in stage dependency graphs.
