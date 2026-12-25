#!/usr/bin/env python3
"""Check evidence registry structure and promotion invariants; no provider calls."""
import json
from pathlib import Path
import sys

STATES = {"discovered", "observed", "tested", "verified", "retired"}
RESULTS = {"pass", "fail", "partial"}

def validate(data):
    errors = []
    if data.get("schema_version") != 1:
        errors.append("unsupported schema version")
    entries = data.get("entries")
    if not isinstance(entries, list) or not entries:
        return errors + ["entries must be a nonempty list"]
    seen = set()
    for entry in entries:
        if not isinstance(entry, dict):
            errors.append("entry must be an object")
            continue
        key = entry.get("id")
        if not isinstance(key, str) or not key or key in seen:
            errors.append(f"missing/duplicate id: {key}")
        seen.add(key)
        for field in ("kind","owner","source","checked_on","limitations"):
            if not isinstance(entry.get(field), str) or not entry[field].strip():
                errors.append(f"{key}: missing {field}")
        state = entry.get("status")
        if state not in STATES:
            errors.append(f"{key}: invalid state")
        record = entry.get("test")
        if state in ("tested","verified") or record is not None:
            if not isinstance(record, dict):
                errors.append(f"{key}: evidence test required")
            else:
                for field in ("procedure","expected","actual"):
                    if not isinstance(record.get(field), str) or not record[field].strip():
                        errors.append(f"{key}: missing test {field}")
                if record.get("result") not in RESULTS:
                    errors.append(f"{key}: invalid test result")
        scope = entry.get("eligible_scope")
        if state == "verified":
            if not isinstance(record, dict) or record.get("result") != "pass":
                errors.append(f"{key}: verified requires pass")
            if not isinstance(scope, str) or not scope.strip():
                errors.append(f"{key}: verified requires limited eligible scope")
        elif scope is not None:
            errors.append(f"{key}: only verified entries can be eligible")
    return errors

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"docs"/"knowledge-registry.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    errors = validate(data)
    print(json.dumps({"ok": not errors,"entries":len(data.get("entries",[])),"errors":errors}, indent=2))
    raise SystemExit(bool(errors))
