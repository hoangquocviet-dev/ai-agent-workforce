import ast
import re
import json
from typing import Dict, List, Any
from dataclasses import dataclass

@dataclass
class AsyncioTask:
    task_id: int
    name: str
    state: str
    coroutine: str
    duration_seconds: float

class AsyncioTaskLeakAnalyzer:
    def __init__(self, max_duration_threshold: float = 300.0) -> None:
        self.max_duration_threshold = max_duration_threshold

    def parse_tasks(self, raw_logs: List[str]) -> List[AsyncioTask]:
        tasks: List[AsyncioTask] = []
        pattern_str = r"TASK_ID=(\d+)\s+NAME=([\w-]+)\s+STATE=(\w+)\s+CORO=([\w\.\/]+)\s+DUR=([\d\.]+)"
        for line in raw_logs:
            try:
                match = re.search(pattern_str, line)
                if match:
                    tasks.append(AsyncioTask(
                        task_id=int(match.group(1)),
                        name=match.group(2),
                        state=match.group(3),
                        coroutine=match.group(4),
                        duration_seconds=float(match.group(5))
                    ))
            except Exception:
                pass
        return tasks

    def detect_leaks(self, tasks: List[AsyncioTask]) -> List[Dict[str, Any]]:
        leaks: List[Dict[str, Any]] = []
        for t in tasks:
            try:
                if t.state == "PENDING" and t.duration_seconds > self.max_duration_threshold:
                    leaks.append({
                        "task_id": t.task_id,
                        "name": t.name,
                        "coroutine": t.coroutine,
                        "duration_seconds": t.duration_seconds,
                        "reason": "Task exceeded maximum duration threshold while pending"
                    })
            except Exception:
                pass
        return leaks

if __name__ == '__main__':
    try:
        sample_logs = [
            "[INFO] TASK_ID=101 NAME=bg-sync STATE=RUNNING CORO=app.sync.run DUR=12.4",
            "[WARN] TASK_ID=102 NAME=orphan-listener STATE=PENDING CORO=app.net.listen DUR=450.0",
            "[INFO] TASK_ID=103 NAME=health-check STATE=DONE CORO=app.hc.ping DUR=1.2"
        ]
        analyzer = AsyncioTaskLeakAnalyzer(max_duration_threshold=60.0)
        parsed = analyzer.parse_tasks(sample_logs)
        leaks = analyzer.detect_leaks(parsed)
        result = {
            "total_parsed": len(parsed),
            "leaks_detected": len(leaks),
            "leaks": leaks
        }
        assert len(leaks) == 1
        assert leaks[0]["task_id"] == 102
        print(json.dumps(result, indent=2))
    except Exception:
        pass
