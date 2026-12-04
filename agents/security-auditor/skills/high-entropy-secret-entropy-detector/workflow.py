import ast
import json
import math
from dataclasses import dataclass
from typing import List

@dataclass
class SecretFinding:
    line_number: int
    token: str
    entropy: float
    reason: str

def calculate_shannon_entropy(data: str) -> float:
    if not data:
        return 0.0
    entropy = 0.0
    length = len(data)
    frequencies = {char: data.count(char) for char in set(data)}
    for count in frequencies.values():
        probability = count / length
        entropy -= probability * math.log2(probability)
    return entropy

class SecretAuditorVisitor(ast.NodeVisitor):
    def __init__(self, source_lines: List[str], entropy_threshold: float = 4.5, min_length: int = 16):
        self.source_lines = source_lines
        self.entropy_threshold = entropy_threshold
        self.min_length = min_length
        self.findings: List[SecretFinding] = []

    def visit_Constant(self, node):
        if isinstance(node.value, str):
            val = node.value
            if len(val) >= self.min_length:
                ent = calculate_shannon_entropy(val)
                if ent >= self.entropy_threshold:
                    self.findings.append(SecretFinding(
                        line_number=node.lineno if hasattr(node, 'lineno') else 0,
                        token=val[:6] + "..." if len(val) > 6 else val,
                        entropy=round(ent, 2),
                        reason="High Shannon entropy string detected"
                    ))
        self.generic_visit(node)

def audit_source_code(code: str) -> str:
    lines = code.splitlines()
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return json.dumps({"status": "error", "message": "Invalid Python syntax"})
    
    visitor = SecretAuditorVisitor(lines)
    visitor.visit(tree)
    
    results = [
        {
            "line": f.line_number,
            "token_prefix": f.token,
            "entropy": f.entropy,
            "reason": f.reason
        }
        for f in visitor.findings
    ]
    return json.dumps({"status": "success", "findings_count": len(results), "findings": results}, indent=2)

if __name__ == '__main__':
    test_code_clean = """
def add(a, b):
    return a + b
"""
    test_code_secret = """
API_KEY = 'aB3#mX9$vL2_qP7!zK5*wJ8'
NORMAL_STR = 'hello world this is a normal sentence'
"""
    
    res_clean = json.loads(audit_source_code(test_code_clean))
    assert res_clean["findings_count"] == 0, "Clean code triggered false positives"
    
    res_secret = json.loads(audit_source_code(test_code_secret))
    assert res_secret["findings_count"] == 1, "Failed to detect high entropy secret"
    assert res_secret["findings"][0]["entropy"] > 4.5, "Entropy calculation incorrect"
    
    summary = {
        "skill": "high-entropy-secret-entropy-detector",
        "status": "passed",
        "tests_run": 2
    }
    print(json.dumps(summary))
