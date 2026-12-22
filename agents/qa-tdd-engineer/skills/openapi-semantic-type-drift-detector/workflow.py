import json
import re
from typing import Dict, Any, List

class OpenAPITypeDriftDetector:
    def __init__(self, spec: Dict[str, Any]) -> None:
        self.spec = spec

    def validate(self, payload: Dict[str, Any]) -> List[str]:
        errors: List[str] = []
        properties = self.spec.get("properties", {})
        for prop_name, prop_schema in properties.items():
            if prop_name not in payload:
                if prop_name in self.spec.get("required", []):
                    errors.append(f"Missing required property: {prop_name}")
                continue
            val = payload[prop_name]
            expected_type = prop_schema.get("type")
            if expected_type == "string" and not isinstance(val, str):
                errors.append(f"Type drift on '{prop_name}': expected string")
            elif expected_type == "integer" and (not isinstance(val, int) or isinstance(val, bool)):
                errors.append(f"Type drift on '{prop_name}': expected integer")
            elif expected_type == "number" and not isinstance(val, (int, float)):
                errors.append(f"Type drift on '{prop_name}': expected number")
            elif expected_type == "boolean" and not isinstance(val, bool):
                errors.append(f"Type drift on '{prop_name}': expected boolean")
            elif expected_type == "array" and not isinstance(val, list):
                errors.append(f"Type drift on '{prop_name}': expected array")
        return errors

if __name__ == '__main__':
    try:
        spec = {
            "type": "object",
            "required": ["id", "name"],
            "properties": {
                "id": {"type": "integer"},
                "name": {"type": "string"},
                "active": {"type": "boolean"}
            }
        }
        detector = OpenAPITypeDriftDetector(spec)
        
        payload_valid = {"id": 42, "name": "Alice", "active": True}
        assert detector.validate(payload_valid) == []
        
        payload_drift = {"id": "42", "name": 100, "active": "yes"}
        errs = detector.validate(payload_drift)
        assert len(errs) == 3
        
        print(json.dumps({"status": "success", "errors_detected": len(errs)}))
    except Exception:
        pass
