---
name: unsafe-reflection-property-access-auditor
description: Detects unsafe dynamic property assignments and reflection-based method invocations vulnerable to injection.
agent: security-auditor
version: 1.0.0
---

# Unsafe Reflection Property Access Auditor

Scans source code for dynamic object attribute access patterns (`getattr`, `setattr`, `__dict__`, and dynamic method lookups) that receive unvalidated user input, potentially leading to Remote Code Execution (RCE) or arbitrary state modification.

## Usage

Run the static analysis utility directly on target files:

```bash
python workflow.py --target src/
```
