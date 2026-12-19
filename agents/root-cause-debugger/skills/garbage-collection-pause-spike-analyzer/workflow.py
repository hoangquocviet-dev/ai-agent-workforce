import json
from typing import List, Dict, Any

def analyze_gc_logs(logs: List[Dict[str, Any]]) -> Dict[str, Any]:
    if not logs:
        return {"status": "ok", "max_pause_ms": 0, "spike_count": 0, "recommendation": "No data."}
    
    pauses = [item.get("pause_ms", 0) for item in logs]
    allocations = [item.get("allocated_mb", 0) for item in logs]
    
    mean_pause = sum(pauses) / len(pauses)
    max_pause = max(pauses)
    spike_threshold = mean_pause * 3.0
    
    spikes = [p for p in pauses if p > spike_threshold or p > 200]
    spike_count = len(spikes)
    
    avg_allocation = sum(allocations) / len(allocations)
    
    recommendation = "Stable"
    if spike_count > 0:
        recommendation = "High GC pause spikes detected. Consider increasing heap size or reducing temporary object allocation churn."
    elif avg_allocation > 500:
        recommendation = "High memory allocation rate detected. Inspect hot paths for excessive object creation."
        
    return {
        "status": "warning" if spike_count > 0 else "ok",
        "total_samples": len(logs),
        "mean_pause_ms": round(mean_pause, 2),
        "max_pause_ms": max_pause,
        "spike_count": spike_count,
        "avg_allocation_mb": round(avg_allocation, 2),
        "recommendation": recommendation
    }

if __name__ == '__main__':
    test_logs_normal = [
        {"timestamp": 100, "pause_ms": 10, "allocated_mb": 30},
        {"timestamp": 101, "pause_ms": 12, "allocated_mb": 32},
        {"timestamp": 102, "pause_ms": 11, "allocated_mb": 29}
    ]
    res_normal = analyze_gc_logs(test_logs_normal)
    assert res_normal["status"] == "ok"
    assert res_normal["spike_count"] == 0

    test_logs_spike = [
        {"timestamp": 200, "pause_ms": 15, "allocated_mb": 100},
        {"timestamp": 201, "pause_ms": 600, "allocated_mb": 950},
        {"timestamp": 202, "pause_ms": 14, "allocated_mb": 110}
    ]
    res_spike = analyze_gc_logs(test_logs_spike)
    assert res_spike["status"] == "warning"
    assert res_spike["spike_count"] == 1
    assert res_spike["max_pause_ms"] == 600

    summary = {
        "skill": "garbage-collection-pause-spike-analyzer",
        "normal_test": res_normal,
        "spike_test": res_spike
    }
    print(json.dumps(summary, indent=2))
