---
name: OpenAPI Path Parameter Mutation & Boundary Validator
description: Validates OpenAPI specifications against path parameter boundary mutation rules and type enforcement constraints.
agent: qa-tdd-engineer
version: 1.0.0
---

# OpenAPI Path Parameter Mutation & Boundary Validator

## Overview
This skill parses OpenAPI JSON structures (simulated via dictionaries) to ensure all path parameters are fully constrained with proper types, patterns, and boundary definitions (minimum, maximum, enum, or regex patterns) to prevent injection and malformed routing issues.

## Usage
Execute `workflow.py` directly to run the self-contained validation checks.
```bash
python3 workflow.py
```
