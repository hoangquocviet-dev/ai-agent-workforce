# Read Replica Lag Routing Auditor

An engineering utility designed for backend architects to audit data access layers for safe read-replica routing practices.

## Features
- **AST & Regex Inspection**: Combines Python Abstract Syntax Tree analysis with regular expression checks to scan database query patterns.
- **Lag Threshold Enforcement**: Flags replica read invocations that omit maximum replication lag tolerances or automatic primary database fallbacks.
- **CI/CD Ready**: Outputs structured JSON reports suitable for automated gate checks.

## Installation & Execution
No external dependencies are required. Run the workflow script directly using Python 3:
```bash
python3 workflow.py
```
