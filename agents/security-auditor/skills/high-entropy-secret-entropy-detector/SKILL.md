---
name: high-entropy-secret-entropy-detector
description: Scans source code and configuration files for hardcoded high-entropy secrets, API keys, and cryptographic tokens using Shannon entropy calculations and regular expression heuristics.
agent: security-auditor
version: 1.0.0
---

# High Entropy Secret and API Key Detector

## Overview
This skill provides automated static analysis for detecting accidental commits of sensitive credentials, API tokens, private keys, and high-entropy strings within source code repositories.

## Capabilities
- Shannon entropy calculation for string literals.
- Regex pattern matching for known secret prefixes (e.g., `sk_live_`, `ghp_`, `AKIA`).
- Configurable entropy thresholds.

## Usage
Execute the workflow script directly via Python 3 to run validation tests and scan target payloads.
```bash
python3 workflow.py
```
