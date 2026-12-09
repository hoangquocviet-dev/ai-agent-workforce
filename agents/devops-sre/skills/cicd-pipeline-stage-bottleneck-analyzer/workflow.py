import json
import re
from dataclasses import dataclass
from typing import Dict, List, Any

@dataclass
class StageMetric:
    name: str
    duration_seconds: float
    dependencies: List[str]
    allow_failure: bool = False

class PipelineBottleneckAnalyzer:
    def __init__(self, max_allowed_stage_duration: float = 300.0):
        self.max_allowed = max_allowed_stage_duration

    def audit_pipeline(self, raw_stages: List[Dict[str, Any]]) -> Dict[str, Any]:
        stages = []
        for s in raw_stages:
            stages.append(StageMetric(
                name=str(s.get('name', 'unknown')),
                duration_seconds=float(s.get('duration_seconds', 0.0)),
                dependencies=list(s.get('dependencies', [])),
                allow_failure=bool(s.get('allow_failure', False))
            ))
        
        total_duration = sum(st.duration_seconds for st in stages)
        bottlenecks = [st.name for st in stages if st.duration_seconds > self.max_allowed]
        
        in_memory_graph = {st.name: st.dependencies for st in stages}
        serial_count = len(stages)
        
        critical_path = max((st.duration_seconds for st in stages), default=0.0)
        concurrency_efficiency = (critical_path / total_duration * 100.0) if total_duration > 0 else 100.0
        
        return {
            "total_stages": len(stages),
            "total_duration_seconds": total_duration,
            "critical_path_seconds": critical_path,
            "bottleneck_stages": bottlenecks,
            "concurrency_efficiency_pct": round(concurrency_efficiency, 2),
            "status": "AUDIT_PASSED" if not bottlenecks else "AUDIT_WARNING"
        }

if __name__ == '__main__':
    sample_data = [
        {"name": "lint", "duration_seconds": 45.0, "dependencies": []},
        {"name": "build", "duration_seconds": 350.0, "dependencies": ["lint"]},
        {"name": "test", "duration_seconds": 120.0, "dependencies": ["build"]}
    ]
    analyzer = PipelineBottleneckAnalyzer(max_allowed_stage_duration=300.0)
    result = analyzer.audit_pipeline(sample_data)
    assert result["total_stages"] == 3
    assert "build" in result["bottleneck_stages"]
    assert result["status"] == "AUDIT_WARNING"
    
    print(json.dumps(result, indent=2))
