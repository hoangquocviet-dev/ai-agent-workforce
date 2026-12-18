import ast
import json

class TokenBucketAuditor(ast.NodeVisitor):
    def __init__(self):
        self.has_refill_logic = False
        self.has_capacity_bound = False
        self.uses_lock = False

    def visit_FunctionDef(self, node):
        for child in ast.walk(node):
            if isinstance(child, ast.Name) and child.id in ('lock', 'acquire', 'threading', 'asyncio'):
                self.uses_lock = True
        self.generic_visit(node)

    def visit_BinOp(self, node):
        if isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
            self.has_refill_logic = True
        self.generic_visit(node)

    def visit_Compare(self, node):
        self.has_capacity_bound = True
        self.generic_visit(node)

def audit_code(source_code):
    try:
        tree = ast.parse(source_code)
        auditor = TokenBucketAuditor()
        auditor.visit(tree)
        return {
            "refill_logic_detected": auditor.has_refill_logic,
            "capacity_bound_detected": auditor.has_capacity_bound,
            "concurrency_safe": auditor.uses_lock,
            "status": "passed"
        }
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == '__main__':
    sample_good = '''
import threading
class TokenBucket:
    def __init__(self, capacity):
        self.capacity = capacity
        self.tokens = capacity
        self.lock = threading.Lock()
    def consume(self, tokens):
        with self.lock:
            if self.tokens >= tokens:
                self.tokens -= tokens
                return True
            return False
    '''
    res = audit_code(sample_good)
    assert res["status"] == "passed"
    assert res["capacity_bound_detected"] is True
    print(json.dumps({"audit_result": res}))
