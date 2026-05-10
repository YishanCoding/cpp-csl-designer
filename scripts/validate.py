import json
import datetime
from pathlib import Path
import jsonschema

SCHEMA_DIR = Path(__file__).parent.parent / "schemas"

class ValidationError(Exception):
    pass

def _load_schema(name: str) -> dict:
    return json.loads((SCHEMA_DIR / name).read_text())

def _coerce_dates(obj):
    if isinstance(obj, dict):
        return {k: _coerce_dates(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_coerce_dates(v) for v in obj]
    if isinstance(obj, (datetime.date, datetime.datetime)):
        return obj.isoformat()
    return obj

def validate_design_md(metadata: dict) -> None:
    schema = _load_schema("design_md_schema.json")
    try:
        jsonschema.validate(_coerce_dates(metadata), schema)
    except jsonschema.ValidationError as e:
        raise ValidationError(f"design.md invalid: {e.message}") from e

def validate_plan_json(plan: dict, platform: str) -> None:
    schema_name = "plan_cpp_schema.json" if platform == "appstore" else "plan_csl_schema.json"
    schema = _load_schema(schema_name)
    try:
        jsonschema.validate(plan, schema)
    except jsonschema.ValidationError as e:
        field = e.path[-1] if e.path else "unknown"
        raise ValidationError(f"plan.json invalid at '{field}': {e.message}") from e

def validate_landscape_status(status: dict) -> None:
    schema = _load_schema("landscape_status_schema.json")
    try:
        jsonschema.validate(status, schema)
    except jsonschema.ValidationError as e:
        field = e.path[-1] if e.path else "unknown"
        raise ValidationError(f"landscape status invalid at '{field}': {e.message}") from e
