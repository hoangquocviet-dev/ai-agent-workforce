import json
import re
import statistics
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class DeadlockEvent:
    victim_tx: str
    survivor_tx: str
    resource_signature: str
    query_fragment: str

class DeadlockTracer:
    def __init__(self, log_lines: List[str]):
        self.log_lines = log_lines
        self.victim_pattern = re.compile(r"DEADLOCK DETECTED.*?victim tx:? ([\w-]+).*?survivor tx:? ([\w-]+).*?resource:? ([\w\.\:]+).*?query:? '([^']+)'", re.IGNORECASE)
        self.generic_victim = re.compile(r"Transaction ([\w-]+) was chosen as deadlock victim", re.IGNORECASE)

    def analyze(self) -> Dict[str, Any]:
        events = []
        resource_counts: Dict[str, int] = {}
        victim_counts: Dict[str, int] = {}

        for line in self.log_lines:
            match = self.victim_pattern.search(line)
            if match:
                v_tx, s_tx, res, q = match.groups()
                events.append(DeadlockEvent(
                    victim_tx=v_tx,
                    survivor_tx=s_tx,
                    resource_signature=res,
                    query_fragment=q
                ))
                resource_counts[res] = resource_counts.get(res, 0) + 1
                victim_counts[v_tx] = victim_counts.get(v_tx, 0) + 1
            else:
                g_match = self.generic_victim.search(line)
                if g_match:
                    v_tx = g_match.group(1)
                    events.append(DeadlockEvent(
                        victim_tx=v_tx,
                        survivor_tx="unknown",
                        resource_signature="unknown_resource",
                        query_fragment="unknown_query"
                    ))
                    victim_counts[v_tx] = victim_counts.get(v_tx, 0) + 1

        top_resources = sorted(resource_counts.items(), key=lambda x: x[1], reverse=True)
        
        return {
            "total_deadlocks": len(events),
            "unique_victims": len(victim_counts),
            "top_contested_resources": top_resources,
            "events": [asdict(e) for e in events]
        }

if __name__ == '__main__':
    sample_logs_a = [
        "2023-10-01 12:00:01 DEADLOCK DETECTED. victim tx: TX-101, survivor tx: TX-102, resource: table:users, query: 'UPDATE users SET status = 1 WHERE id = 5'",
        "2023-10-01 12:05:22 DEADLOCK DETECTED. victim tx: TX-103, survivor tx: TX-101, resource: table:orders, query: 'SELECT * FROM orders FOR UPDATE'"
    ]
    
    sample_logs_b = [
        "Transaction TX-999 was chosen as deadlock victim"
    ]

    tracer_a = DeadlockTracer(sample_logs_a)
    res_a = tracer_a.analyze()
    assert res_a["total_deadlocks"] == 2
    assert res_a["top_contested_resources"][0][0] == "table:users"

    tracer_b = DeadlockTracer(sample_logs_b)
    res_b = tracer_b.analyze()
    assert res_b["total_deadlocks"] == 1
    assert res_b["unique_victims"] == 1

    print(json.dumps({
        "status": "success",
        "test_a_summary": res_a,
        "test_b_summary": res_b
    }, indent=2))
