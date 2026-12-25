# Resilient Cache Stampede Guard Validator

Automated AST parser ensuring that high-concurrency backend services protect data stores from cache stampede events.

## Usage
Execute the validation workflow directly:
```bash
python workflow.py
```

## Verification Rules
- **STAMPEDE-01**: Checks for mutex lock acquisition during cache population.
- **STAMPEDE-02**: Checks for probabilistic early expiration calculation.
