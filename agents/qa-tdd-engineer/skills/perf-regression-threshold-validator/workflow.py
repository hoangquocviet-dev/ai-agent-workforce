import json
import statistics
from dataclasses import dataclass
from typing import Dict, List, Any

@dataclass
class ThresholdConfig:
    max_median_ms: float
    max_p95_ms: float

class PerfRegressionValidator:
    def __init__(self, config: ThresholdConfig):
        self.config = config

    def validate(self, benchmark_data: Dict[str, List[float]]) -> Dict[str, Any]:
        results = {}
        failed = False

        for operation, samples in benchmark_data.items():
            if not samples:
                results[operation] = {"status": "error", "reason": "no samples"}
                failed = True
                continue

            sorted_samples = sorted(samples)
            median = statistics.median(sorted_samples)
            p95_idx = int(len(sorted_samples) * 0.95)
            p95 = sorted_samples[min(p95_idx, len(sorted_samples) - 1)]

            median_pass = median <= self.config.max_median_ms
            p95_pass = p95 <= self.config.max_p95_ms

            op_passed = median_pass and p95_pass
            if not op_passed:
                failed = True

            results[operation] = {
                "median_ms": median,
                "p95_ms": p95,
                "median_pass": median_pass,
                "p95_pass": p95_pass,
                "passed": op_passed
            }

        return {
            "failed": failed,
            "operations": results
        }

if __name__ == '__main__':
    config = ThresholdConfig(max_median_ms=50.0, max_p95_ms=120.0)
    validator = PerfRegressionValidator(config)

    test_data = {
        "user_login": [12.0, 15.0, 18.0, 22.0, 95.0],
        "data_export": [45.0, 52.0, 110.0, 250.0]
    }

    report = validator.validate(test_data)
    assert report["failed"] is True, "Should fail due to data_export exceeding thresholds"
    assert report["operations"]["user_login"]["passed"] is True
    assert report["operations"]["data_export"]["passed"] is False

    print(json.dumps(report, indent=2))
