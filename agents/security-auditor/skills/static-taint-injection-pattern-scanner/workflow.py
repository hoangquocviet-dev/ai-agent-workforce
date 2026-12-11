import ast
import json
import typing

class TaintScanner(ast.NodeVisitor):
    def __init__(self, sinks: typing.List[str], sanitizers: typing.List[str]) -> None:
        self.sinks = sinks
        self.sanitizers = sanitizers
        self.findings: typing.List[typing.Dict[str, typing.Any]] = []
        self.current_assignments: typing.Set[str] = set()

    def visit_Assign(self, node: ast.Assign) -> typing.Any:
        for target in node.targets:
            if isinstance(target, ast.Name):
                if self._contains_sink_or_unsanitized(node.value):
                    self.current_assignments.add(target.id)
                    self.findings.append({
                        "type": "taint_flow",
                        "target": target.id,
                        "lineno": node.lineno
                    })
        self.generic_visit(node)

    def _contains_sink_or_unsanitized(self, node: ast.AST) -> bool:
        found = False
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                func_name = ""
                if isinstance(child.func, ast.Name):
                    func_name = child.func.id
                if func_name in self.sinks:
                    found = True
                if func_name in self.sanitizers:
                    found = False
        return found

def run_audit(code: str) -> str:
    try:
        tree = ast.parse(code)
        scanner = TaintScanner(sinks=["execute", "eval_query"], sanitizers=["escape_val"])
        scanner.visit(tree)
        return json.dumps({"status": "success", "findings": scanner.findings})
    except SyntaxError as e:
        return json.dumps({"status": "error", "message": str(e)})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})

if __name__ == '__main__':
    code_sample = """
unsafe_var = execute(user_input)
safe_var = escape_val(user_input)
    """
    res = run_audit(code_sample)
    data = json.loads(res)
    assert data["status"] == "success"
    assert len(data["findings"]) == 1
    print(json.dumps({"result": "pass", "audit_output": data}))
