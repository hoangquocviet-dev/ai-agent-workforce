import ast
import json
import re
from typing import List, Dict, Any

class APINamingVisitor(ast.NodeVisitor):
    def __init__(self) -> None:
        self.violations: List[Dict[str, Any]] = []

    def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
        self.generic_visit(node)
        name = node.name
        if name.startswith('get_') or name.startswith('post_') or name.startswith('put_') or name.startswith('delete_'):
            parts = name.split('_', 1)
            if len(parts) > 1:
                resource = parts[1]
                if not re.match(r'^[a-z]+(_[a-z]+)*$', resource):
                    self.violations.append({
                        "function": name,
                        "line": node.lineno,
                        "message": "API handler resource part must be valid snake_case"
                    })

def audit_code(source_code: str) -> str:
    try:
        tree = ast.parse(source_code)
        visitor = APINamingVisitor()
        visitor.visit(tree)
        return json.dumps({"status": "success", "violations": visitor.violations})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

if __name__ == '__main__':
    valid_code = "def get_user_profile():\n    pass\n"
    invalid_code = "def get_UserProfile():\n    pass\n"
    
    res_valid = json.loads(audit_code(valid_code))
    assert res_valid["status"] == "success"
    assert len(res_valid["violations"]) == 0
    
    res_invalid = json.loads(audit_code(invalid_code))
    assert len(res_invalid["violations"]) == 1
    
    print(json.dumps({"result": "ALL TESTS PASSED", "violations_found": len(res_invalid["violations"])}))
