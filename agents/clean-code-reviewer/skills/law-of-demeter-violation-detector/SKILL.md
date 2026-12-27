---
name: law-of-demeter-violation-detector
description: Detects Law of Demeter violations (train wreck patterns) in AST method calls.
agent: clean-code-reviewer
version: 1.0.0
---

# Law of Demeter Violation Detector

Analyzes Python AST to identify chained attribute access and method calls that violate the Law of Demeter (often called 'train wrecks'), ensuring loose coupling and better encapsulation.

## Overview

- Scans Python source code using the `ast` module.
- Tracks chained attribute and call expressions exceeding a configurable threshold of dot-separators (default: > 2).
- Outputs line numbers, exact expressions, and remediation recommendations.

## Usage

```bash
python3 workflow.py
```
