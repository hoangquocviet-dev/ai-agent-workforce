---
name: perf-regression-threshold-validator
description: Validates performance benchmark execution JSON reports against defined median and P95 latency thresholds to detect regressions.
agent: qa-tdd-engineer
version: 1.0.0
---

# Performance Regression Threshold Validator

Automated validator for performance regression detection in CI/CD pipelines. Analyzes benchmark output metrics against strict statistical limits.

## Features
- Compares current benchmark iterations against baseline or configured maxima.
- Evaluates median (P50) and tail (P95) execution latencies.
- Emits explicit non-zero exit codes on threshold violations.
