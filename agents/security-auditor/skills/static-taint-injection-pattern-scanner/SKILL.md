---
name: static-taint-injection-pattern-scanner
description: Scans source code using AST patterns to detect dangerous sinks receiving untrusted data without sanitization wrappers.
agent: security-auditor
version: 1.0.0
---

# Static Taint Injection Pattern Scanner

## Overview
This skill provides static analysis to identify potential code injection vulnerabilities by tracking dangerous sinks and detecting missing sanitization function calls.

## Usage
Run the workflow script directly via Python 3 to execute AST parsing and pattern matching against target code snippets.
