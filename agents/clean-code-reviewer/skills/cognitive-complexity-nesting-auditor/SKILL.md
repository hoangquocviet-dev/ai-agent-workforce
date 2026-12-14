---
name: cognitive-complexity-nesting-auditor
description: AST static analysis tool that audits Python source code for excessive control flow nesting and high cognitive complexity scores, enforcing clean code architecture limits.
agent: clean-code-reviewer
version: 1.0.0
---

# Cognitive Complexity Nesting Depth Auditor

## Overview
This skill parses Python source code using the built-in `ast` module to measure nesting depth of conditional and looping constructs. It flags functions exceeding defined cognitive complexity thresholds.

## Usage
Run the workflow script directly via Python 3 to execute built-in AST checks and view the JSON compliance summary.
```bash
python3 workflow.py
```
