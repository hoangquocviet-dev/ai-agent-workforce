import ast
import json
from dataclasses import dataclass, asdict
from typing import List

@dataclass
class AuditFinding:
    rule_id: str
    severity: str
    message: str
    line: int

class RateLimiterAuditor(ast.NodeVisitor):
    def __init__(self, source_code: str):
        self.source_code = source_code
        self.findings: List[AuditFinding] = []
        self.has_lua_script = False
        self.has_pipeline = False
        self.redis_reads = 0
        self.redis_writes = 0

    def visit_Call(self, node: ast.Call):
        if isinstance(node.func, ast.Attribute):
            method_name = node.func.attr.lower()
            if method_name in ('get', 'hget', 'zcard'):
                self.redis_reads += 1
            elif method_name in ('set', 'setex', 'hset', 'zadd', 'incr'):
                self.redis_writes += 1
            elif method_name in ('eval', 'evalsha'):
                self.has_lua_script = True
            elif method_name in ('pipeline', 'multi'):
                self.has_pipeline = True
        self.generic_visit(node)

    def audit(self) -> List[AuditFinding]:
        tree = ast.parse(self.source_code)
        self.visit(tree)

        if self.redis_reads > 0 and self.redis_writes > 0 and not self.has_lua_script and not self.has_pipeline:
            self.findings.append(AuditFinding(
                rule_id="RL001",
                severity="HIGH",
                message="Non-atomic Redis read-modify-write pattern detected. Use Lua scripting (`eval`) or pipelines to prevent race conditions in distributed rate limiting.",
                line=1
            ))
        return self.findings

def run_audit(code: str) -> str:
    auditor = RateLimiterAuditor(code)
    findings = auditor.audit()
    return json.dumps({
        "status": "FAIL" if findings else "PASS",
        "findings": [asdict(f) for f in findings]
    }, indent=2)

if __name__ == '__main__':
    # Test Case 1: Unsafe non-atomic rate limiter
    unsafe_code = '''
class RedisRateLimiter:
    def allow_request(self, client_id):
        current = redis_client.get(client_id)
        if current and int(current) > 100:
            return False
        redis_client.incr(client_id)
        return True
'''
    res1 = json.loads(run_audit(unsafe_code))
    assert res1["status"] == "FAIL"
    assert res1["findings"][0]["rule_id"] == "RL001"

    # Test Case 2: Safe atomic Lua-backed rate limiter
    safe_code = '''
class LuaRateLimiter:
    def allow_request(self, client_id):
        return redis_client.eval("return 1", 1, client_id)
'''
    res2 = json.loads(run_audit(safe_code))
    assert res2["status"] == "PASS"

    print(json.dumps({
        "success": True,
        "tested_cases": 2,
        "message": "Sliding Window Rate Limiter Auditor executed successfully."
    }, indent=2))
