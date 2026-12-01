import ast
import json
import statistics
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

@dataclass
class FlakyReport:
    test_name: str
    jitter_score: float
    smells_detected: List[str]
    recommendation: str

class TimingJitterAnalyzer(ast.NodeVisitor):
    def __init__(self):
        self.smells = []
        
    def visit_Call(self, node: ast.Call):
        if isinstance(node.func, ast.Attribute) and node.func.attr == 'sleep':
            self.smells.append("Unsafe explicit time.sleep() detected")
        elif isinstance(node.func, ast.Name) and node.func.id == 'sleep':
            self.smells.append("Unsafe explicit sleep() call detected")
        self.generic_visit(node)

    def visit_While(self, node: ast.While):
        self.smells.append("Potential busy-wait while loop without proper async yield/backoff")
        self.generic_visit(node)

def analyze_test_suite(source_code: str, execution_durations: List[float]) -> FlakyReport:
    tree = ast.parse(source_code)
    analyzer = TimingJitterAnalyzer()
    analyzer.visit(tree)
    
    if execution_durations and len(execution_durations) > 1:
        mean_val = statistics.mean(execution_durations)
        stdev_val = statistics.stdev(execution_durations)
        jitter = (stdev_val / mean_val) if mean_val > 0 else 0.0
    else:
        jitter = 0.0
        
    recommendations = []
    if analyzer.smells:
        recommendations.append("Replace hardcoded sleeps or busy loops with event-driven awaits or condition variables.")
    if jitter > 0.25:
        recommendations.append(f"High duration jitter ({jitter:.2f}); investigate resource contention or non-deterministic mocks.")
    if not recommendations:
        recommendations.append("Test timing profile looks stable.")
        
    return FlakyReport(
        test_name="TestAsyncWorkflow",
        jitter_score=round(jitter, 3),
        smells_detected=analyzer.smells,
        recommendation=" ".join(recommendations)
    )

if __name__ == '__main__':
    sample_code_flaky = '''
import time

def test_feature():
    time.sleep(2.5)
    while not ready:
        pass
    '''
    
    durations = [1.2, 1.3, 2.8, 1.4, 3.1]
    report = analyze_test_suite(sample_code_flaky, durations)
    output = asdict(report)
    
    print(json.dumps(output, indent=2))
    
    assert output["jitter_score"] > 0.2
    assert len(output["smells_detected"]) >= 2
    assert "time.sleep" in output["smells_detected"].__repr__()
