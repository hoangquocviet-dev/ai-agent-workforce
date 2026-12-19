# Garbage Collection Pause Spike Analyzer

Part of the `root-cause-debugger` autonomous agent suite. This skill analyzes garbage collection telemetry to isolate production tail latency spikes caused by memory allocation churn and stop-the-world pauses.

## Features
- Deterministic pause statistics computation.
- Anomaly isolation for outlier garbage collection durations.
- Actionable tuning recommendations for heap allocation reduction.

## Execution
Run the workflow directly via Python:
```bash
python workflow.py
```
