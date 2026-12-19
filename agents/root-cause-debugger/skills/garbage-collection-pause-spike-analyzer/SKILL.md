---
name: garbage-collection-pause-spike-analyzer
description: Isolates production tail-latency spikes caused by high-frequency garbage collection stop-the-world pauses and memory allocation churn.
agent: root-cause-debugger
version: 1.0.0
---

# Garbage Collection Pause Spike Analyzer

## Overview
The `garbage-collection-pause-spike-analyzer` skill inspects application telemetry, GC logs, and memory allocation metrics to isolate root causes of latency degradation and tail latency spikes resulting from excessive garbage collection pressure and stop-the-world pauses.

## Capabilities
- **Pause Anomaly Detection**: Identifies outliers in GC pause duration logs.
- **Allocation Churn Correlation**: Links rapid generation promotion rates with latency degradation.
- **Remediation Advisor**: Recommends heap sizing and object pool configurations.

## Usage Example
```python
from workflow import analyze_gc_logs

report = analyze_gc_logs([
    {"timestamp": 1000, "pause_ms": 12, "allocated_mb": 45},
    {"timestamp": 1001, "pause_ms": 450, "allocated_mb": 890},
    {"timestamp": 1002, "pause_ms": 15, "allocated_mb": 50}
])
print(report)
```
