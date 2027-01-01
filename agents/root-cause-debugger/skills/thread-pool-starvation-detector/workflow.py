import json
import statistics
from dataclasses import dataclass
from typing import List, Dict, Any

@dataclass
class StarvationReport:
    pool_name: str
    total_threads: int
    blocked_count: int
    waiting_count: int
    runnable_count: int
    avg_queue_wait_ms: float
    starvation_detected: bool

class ThreadPoolStarvationDetector:
    def __init__(self, max_queue_wait_threshold_ms: float = 500.0, blocked_ratio_threshold: float = 0.3):
        self.max_queue_wait_threshold_ms = max_queue_wait_threshold_ms
        self.blocked_ratio_threshold = blocked_ratio_threshold

    def analyze(self, telemetry: Dict[str, Any]) -> Dict[str, Any]:
        pool_name = telemetry.get("pool_name", "default-pool")
        threads = telemetry.get("threads", [])
        queue_waits = telemetry.get("queue_wait_times_ms", [0.0])
        
        total = len(threads)
        if total == 0:
            return {
                "pool_name": pool_name,
                "total_threads": 0,
                "blocked_count": 0,
                "waiting_count": 0,
                "runnable_count": 0,
                "avg_queue_wait_ms": 0.0,
                "starvation_detected": False
            }
            
        blocked = sum(1 for t in threads if t.get("state") == "BLOCKED")
        waiting = sum(1 for t in threads if t.get("state") == "WAITING")
        runnable = sum(1 for t in threads if t.get(
            "state") == "RUNNABLE")
            
        avg_wait = statistics.mean(queue_waits) if queue_waits else 0.0
        blocked_ratio = blocked / total
        
        is_starved = (blocked_ratio >= self.blocked_ratio_threshold) or (avg_wait >= self.max_queue_wait_threshold_ms)
        
        return {
            "pool_name": pool_name,
            "total_threads": total,
            "blocked_count": blocked,
            "waiting_count": waiting,
            "runnable_count": runnable,
            "avg_queue_wait_ms": round(avg_wait, 2),
            "starvation_detected": is_starved
        }

if __name__ == "__main__":
    detector = ThreadPoolStarvationDetector()
    
    payload_healthy = {
        "pool_name": "api-worker-pool",
        "threads": [
            {"id": 1, "state": "RUNNABLE"},
            {"id": 2, "state": "WAITING"},
            {"id": 3, "state": "RUNNABLE"},
            {"id": 4, "state": "WAITING"}
        ],
        "queue_wait_times_ms": [12.5, 5.0, 8.2]
    }
    
    payload_starved = {
        "pool_name": "db-io-pool",
        "threads": [
            {"id": 1, "state": "BLOCKED"},
            {"id": 2, "state": "BLOCKED"},
            {"id": 3, "state": "BLOCKED"},
            {"id": 4, "state": "WAITING"}
        ],
        "queue_wait_times_ms": [650.0, 820.4, 710.1]
    }
    
    res_healthy = detector.analyze(payload_healthy)
    res_starved = detector.analyze(payload_starved)
    
    assert res_healthy["starvation_detected"] is False
    assert res_starved["starvation_detected"] is True
    
    summary = {
        "status": "success",
        "analyzed_pools": 2,
        "results": [res_healthy, res_starved]
    }
    print(json.dumps(summary, indent=2))
