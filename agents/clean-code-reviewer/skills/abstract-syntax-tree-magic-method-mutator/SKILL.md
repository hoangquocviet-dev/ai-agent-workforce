---
name: abstract-syntax-tree-magic-method-mutator
description: Detects anti-patterns, misuse, and performance traps within Python dunder (magic) methods using rigorous AST traversal.
agent: clean-code-reviewer
version: 1.0.0
---

# Abstract Syntax Tree Magic Method Mutator

## Overview
This skill audits Python codebase repositories specifically focusing on special dunder methods (`__init__`, `__str__`, `__eq__`, `__getitem__`, etc.). It flags severe anti-patterns including heavy I/O or database operations inside initialization, missing hash/equality consistency pairs, and high cognitive complexity within method blocks.

## Core Capabilities
- **Dunder Safety Analysis**: Identifies blocking I/O and synchronous network calls inside `__init__` and `__del__`.
- **Symmetry Checks**: Verifies that implementing `__eq__` also correctly implements or delegates `__hash__` appropriately.
- **Complexity Guard**: Calculates nested block depth and branching inside magic hooks to prevent unmaintainable abstractions.
