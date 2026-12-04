# High Entropy Secret and Entropy Detector

An autonomous engineering skill designed for the `security-auditor` agent to scan Python AST nodes for hardcoded credentials using Shannon entropy metrics.

## Installation & Requirements
- Python 3.8+
- Zero external dependencies (uses standard library modules only: `ast`, `math`, `json`, `dataclasses`).

## Execution
Run the built-in test suite:
```bash
python3 workflow.py
```
