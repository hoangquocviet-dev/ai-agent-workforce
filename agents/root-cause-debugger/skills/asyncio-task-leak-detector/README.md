# Asyncio Task Leak Detector

Analyzes Python asynchronous workloads to isolate leaked and orphaned `asyncio.Task` instances that contribute to memory leaks and resource deadlocks.

## Quick Start
Run the analysis workflow:
```bash
python workflow.py
```

## Implementation
Adheres strictly to the Root-Cause Debugger sandbox specifications.
