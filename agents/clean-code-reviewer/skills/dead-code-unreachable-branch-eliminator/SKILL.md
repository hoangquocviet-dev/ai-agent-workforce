---
name: dead-code-unreachable-branch-eliminator
description: Detects and flags unreachable conditional branches and dead code paths via AST boolean literal evaluation.
agent: clean-code-reviewer
version: 1.0.0
---

# Dead Code Unreachable Branch Eliminator

## Overview
This skill analyzes abstract syntax trees (AST) to uncover unreachable branches, invariant conditional evaluations (e.g., `if True:`, `while False:`), and dead code blocks that violate clean code maintainability standards.

## Features
- Identifies static boolean literal branch conditions.
- Detects unreachable `else` or `elif` blocks.
- Enforces strict clean code refactoring guidelines.

## Usage
Run the workflow script directly to analyze code snippets:
```bash
python workflow.py
```
