---
name: API Naming Convention Auditor
agent: clean-code-reviewer
version: 1.0.0
description: Audits Python API controller route endpoints and function names for RESTful consistency, proper casing, and naming standards.
---

# API Naming Convention Auditor

## Overview
This skill parses Python source code via the `ast` module to inspect API route definitions and controller method names, enforcing kebab-case or snake_case conventions and standardized HTTP action verbs.

## Usage
Run the workflow script directly to execute self-tests and validate source snippets:
```bash
python workflow.py
```
