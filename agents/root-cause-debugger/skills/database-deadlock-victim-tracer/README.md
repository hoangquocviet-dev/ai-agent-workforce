# Database Deadlock Victim Tracer

Isolates database deadlock victims and maps contention paths from raw engine logs.

## Usage
```python
from workflow import DeadlockTracer

tracer = DeadlockTracer(log_lines)
report = tracer.analyze()
print(report)
```
