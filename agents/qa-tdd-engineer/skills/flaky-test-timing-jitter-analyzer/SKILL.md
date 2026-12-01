---
name: flaky-test-timing-jitter-analyzer
description: Detects flaky tests caused by hardcoded timeouts, async race conditions, and execution timing jitter using AST analysis and test execution run metrics.
agent: qa-tdd-engineer
version: 1.0.0
---

# Flaky Test Timing Jitter Analyzer

## Overview
This skill analyzes test suite execution logs and test source code AST to identify timing-dependent flakiness, such as unsafe `time.sleep` calls, tight polling loops without backoff, and high variance in test run durations across repeated executions.

## Capabilities
- **AST Smell Detection**: Scans Python test code for hardcoded sleep durations and missing synchronization primitives.
- **Jitter Scoring**: Computes statistical dispersion (coefficient of variation, standard deviation) of test execution durations across multiple iterations.
- **Actionable Remediation**: Replaces fragile delays with event-driven or bounded exponential backoff patterns.

## Usage
Run the workflow script directly to analyze test logs and source paths:
```bash
python3 workflow.py
```
