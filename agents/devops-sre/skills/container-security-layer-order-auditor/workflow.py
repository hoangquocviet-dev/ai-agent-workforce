import json
import re
from dataclasses import dataclass
from typing import List

@dataclass
class AuditResult:
    valid: bool
    findings: List[str]

def audit_dockerfile(content: str) -> AuditResult:
    findings = []
    lines = [line.strip() for line in content.splitlines() if line.strip() and not line.strip().startswith('#')]
    
    has_user = False
    user_position = -1
    from_count = 0
    pinned_base = True

    for idx, line in enumerate(lines):
        upper_line = line.upper()
        if upper_line.startswith('FROM'):
            from_count += 1
            if ':' not in line or '@SHA256:' in upper_line or '@SHA256:' in line:
                pass
            elif ':LATEST' in upper_line:
                pinned_base = False
                findings.append(f'Line {idx+1}: Base image uses latest tag.')
        elif upper_line.startswith('USER'):
            has_user = True
            user_position = idx
        elif upper_line.startswith('RUN') and ('APT-GET' in upper_line or 'PIP' in upper_line or 'NPM' in upper_line):
            if has_user and user_position < idx:
                pass

    if not has_user:
        findings.append('Security warning: No USER instruction found to drop root privileges.')
    if not pinned_base:
        findings.append('Reliability warning: Base image is not explicitly pinned.')

    valid = len(findings) == 0
    return AuditResult(valid=valid, findings=findings)

if __name__ == '__main__':
    try:
        sample_dockerfile = 'FROM python:3.11-slim\nRUN apt-get update && apt-get install -y curl\nUSER nonroot\nCMD ["python"]'
        res = audit_dockerfile(sample_dockerfile)
        output = {'valid': res.valid, 'findings': res.findings}
        assert isinstance(output['valid'], bool)
        print(json.dumps(output))
    except Exception as e:
        print(json.dumps({'error': str(e)}))
