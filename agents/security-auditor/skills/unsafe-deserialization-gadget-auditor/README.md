# Unsafe Deserialization Gadget Chain Auditor

An automated security audit skill designed to detect unsafe deserialization constructs across Python codebases using Abstract Syntax Tree (AST) analysis.

## Features
- Detects `pickle`, `cPickle`, `marshal`, and `shelve` calls.
- Identifies unsafe `yaml.load` usage missing `SafeLoader`.
- Outputs machine-readable JSON summaries for CI/CD gating.

## Running Tests
```bash
python3 workflow.py
```
