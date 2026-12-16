import json
import re
from typing import Dict, Any, List

class OpenAPIParamValidator:
    def __init__(self, spec: Dict[str, Any]) -> None:
        self.spec = spec

    def validate(self) -> List[str]:
        errors: List[str] = []
        paths = self.spec.get("paths", {}) if isinstance(self.spec, dict) else {}
        for path, path_item in paths.items():
            if not isinstance(path_item, dict):
                continue
            path_params = re.findall(r"\{([^/\}]+)\}", path)
            for method, operation in path_item.items():
                if not isinstance(operation, dict):
                    continue
                parameters = operation.get("parameters", [])
                param_map = {}
                for p in parameters:
                    if isinstance(p, dict) and p.get("in") == "path" and "name" in p:
                        param_map[p["name"]] = p
                for p_name in path_params:
                    if p_name not in param_map:
                        errors.append("Missing path parameter definition for: " + p_name)
                    else:
                        p_def = param_map[p_name]
                        schema = p_def.get("schema", {})
                        if not isinstance(schema, dict) or "type" not in schema:
                            errors.append("Parameter " + p_name + " lacks schema or type definition")
        return errors

if __name__ == "__main__":
    valid_spec = {
        "paths": {
            "/users/{id}": {
                "get": {
                    "parameters": [
                        {
                            "name": "id",
                            "in": "path",
                            "schema": {"type": "integer", "minimum": 1}
                        }
                    ]
                }
            }
        }
    }
    invalid_spec = {
        "paths": {
            "/users/{id}": {
                "get": {
                    "parameters": []
                }
            }
        }
    }
    try:
        validator_v = OpenAPIParamValidator(valid_spec)
        res_v = validator_v.validate()
        assert len(res_v) == 0, "Expected 0 errors for valid spec"

        validator_i = OpenAPIParamValidator(invalid_spec)
        res_i = validator_i.validate()
        assert len(res_i) > 0, "Expected errors for invalid spec"

        output = {"status": "success", "valid_errors": len(res_v), "invalid_errors": len(res_i)}
        print(json.dumps(output))
    except Exception as e:
        error_output = {"status": "error", "message": str(e)}
        print(json.dumps(error_output))
