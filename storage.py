import json
from pathlib import Path

def ensure_file(path: str, default):
    p = Path(path)
    if not p.exists():
        p.write_text(json.dumps(default, indent=2), encoding="utf-8")

def load_json(path: str, default):
    ensure_file(path, default)
    p = Path(path)
    try:
        return json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        p.write_text(json.dumps(default, indent=2), encoding="utf-8")
        return default

def save_json(path: str, data) -> None:
    p = Path(path)
    p.write_text(json.dumps(data, indent=2), encoding="utf-8")
