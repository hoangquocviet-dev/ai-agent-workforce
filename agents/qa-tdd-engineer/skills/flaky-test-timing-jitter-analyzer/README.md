# Flaky Test Timing Jitter Analyzer

An autonomous engineering skill for the `qa-tdd-engineer` agent to detect and diagnose test flakiness stemming from execution timing variance and bad synchronization patterns.

## Features
- AST-based anti-pattern detection (`time.sleep`, busy-wait loops).
- Statistical run-duration analysis (coefficient of variation / jitter scoring).
- Actionable reporting formatted as JSON for automated CI/CD gating.

## Execution
```bash
python3 workflow.py
```
