---
name: Unsafe Deserialization Gadget Chain Auditor
description: Scans source code and configuration manifests for dangerous deserialization patterns, unsafe pickle/yaml/marshal calls, and known gadget chain indicators in Python and JavaScript.
agent: security-auditor
version: 1.0.0
---

# Unsafe Deserialization Gadget Chain Auditor

## Overview
The `unsafe-deserialization-gadget-auditor` skill inspects Abstract Syntax Trees (AST) and text streams for insecure object deserialization patterns that can lead to Remote Code Execution (RCE). It targets risky functions like `pickle.loads`, `yaml.load` (without SafeLoader), `marshal.load`, and unsafe object instantiation sinks.

## Capabilities
- **AST Pattern Matching**: Recursively inspects Python function calls and imports for known insecure deserialization modules.
- **Risk Scoring**: Computes risk levels (CRITICAL, HIGH, MEDIUM) based on the context and sink severity.
- **Remediation Guidance**: Generates direct recommendations to replace vulnerable loaders with safe alternatives (e.g., `yaml.safe_load`, JSON).

## Usage
Execute the workflow scanner directly against your codebase:
```bash
python3 workflow.py --target src/
```
