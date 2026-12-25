import ast
import json
import sys
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class ValidationFinding:
    rule_id: str
    severity: str
    message: str
    line_number: int

class StampedeGuardVisitor(ast.NodeVisitor):
    def __init__(self):
        self.findings: List[ValidationFinding] = []
        self.has_lock_mechanism = False
        self.has_probabilistic_jitter = False

    def visit_FunctionDef(self, node: ast.FunctionDef):
        func_source = ast.unparse(node).lower()
        if 'lock' in func_source or 'mutex' in func_source or 'redis' in func_source and 'setnx' in func_source:
            self.has_lock_mechanism = True
        if 'random' in func_source or 'beta' in func_source or 'delta' in func_source or 'exp' in func_source:
            self.has_probabilistic_jitter = True
        self.generic_visit(node)

def analyze_cache_code(source_code: str) -> dict:
    try:
        tree = ast.parse(source_code)
    except SyntaxError as e:
        return {"error": f"Syntax error in source code: {e}", "passed": False}

    visitor = StampedeGuardVisitor()
    visitor.visit(tree)

    findings = []
    if not visitor.has_lock_mechanism:
        findings.append(ValidationFinding(
            rule_id="STAMPEDE-01",
            severity="HIGH",
            message="Cache retrieval function lacks distributed lock or mutex serialization for cache miss paths.",
            line_number=1
        ))

    if not visitor.has_probabilistic_jitter:
        findings.append(ValidationFinding(
            rule_id="STAMPEDE-02",
            severity="MEDIUM",
            message="Cache validation logic does not exhibit probabilistic early expiration (XFetch jitter).",
            line_number=1
        ))

    passed = len(findings) == 0
    return {
        "passed": passed,
        "findings": [asdict(f) for f in findings]
    }

if __name__ == '__main__':
    secure_cache_code = '''
def get_user_data(user_id):
    lock = acquire_distributed_lock(f"lock:{user_id}")
    if not lock:
        return fetch_from_fallback(user_id)
    try:
        val = cache.get(user_id)
        if val and not is_expired_probabilistically(val, beta=1.5):
            return val
        data = database.query(user_id)
        cache.set(user_id, data)
        return data
    finally:
        lock.release()
'''

    insecure_cache_code = '''
def get_user_data(user_id):
    val = cache.get(user_id)
    if val:
        return val
    data = database.query(user_id)
    cache.set(user_id, data)
    return data
'''

    res_secure = analyze_cache_code(secure_cache_code)
    assert res_secure["passed"] == True, "Secure cache implementation failed validation"

    res_insecure = analyze_cache_code(insecure_cache_code)
    assert res_insecure["passed"] == False, "Insecure cache implementation should have failed"
    assert len(res_insecure["findings"]) == 2

    output = {
        "status": "success",
        "secure_validated": res_secure["passed"],
        "insecure_findings_count": len(res_insecure["findings"])
    }
    print(json.dumps(output, indent=2))
    sys.exit(0)
