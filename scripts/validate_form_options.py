#!/usr/bin/env python3
"""Validate form_options.json + registry.json structure (MJ-D1).

Minimal schema: required keys present, types sane. Does not freeze every
optional field (format still evolves). Exit 1 on first hard failure.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def fail(msg: str) -> None:
    print(f"FAIL {msg}", file=sys.stderr)
    raise SystemExit(1)


def main() -> int:
    reg_path = ROOT / "registry" / "registry.json"
    if not reg_path.is_file():
        fail(f"missing {reg_path}")
    reg = json.loads(reg_path.read_text(encoding="utf-8"))
    if reg.get("schema_version") is None:
        fail("registry.schema_version required")
    juris = reg.get("jurisdictions")
    if not isinstance(juris, list) or not juris:
        fail("registry.jurisdictions must be a non-empty list")
    ids = set()
    for j in juris:
        if not isinstance(j, dict) or not j.get("id"):
            fail("jurisdiction entry missing id")
        if j["id"] in ids:
            fail(f"duplicate jurisdiction id {j['id']}")
        ids.add(j["id"])

    files = sorted(ROOT.rglob("form_options.json"))
    if not files:
        fail("no form_options.json found")

    errors = 0
    for path in files:
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            print(f"FAIL {path}: invalid JSON ({e})", file=sys.stderr)
            errors += 1
            continue
        if not isinstance(data, dict):
            print(f"FAIL {path}: root must be object", file=sys.stderr)
            errors += 1
            continue
        for key in ("jurisdiction", "language_options"):
            if key not in data:
                print(f"FAIL {path}: missing required key {key!r}", file=sys.stderr)
                errors += 1
        lo = data.get("language_options")
        if lo is not None and not isinstance(lo, (list, dict)):
            print(f"FAIL {path}: language_options must be list or object", file=sys.stderr)
            errors += 1
        ui = data.get("ui")
        if ui is not None:
            if not isinstance(ui, dict):
                print(f"FAIL {path}: ui must be object", file=sys.stderr)
                errors += 1
            elif "language" in ui and not isinstance(ui["language"], str):
                print(f"FAIL {path}: ui.language must be string", file=sys.stderr)
                errors += 1

    if errors:
        print(f"form_options: {errors} error(s) across {len(files)} files", file=sys.stderr)
        return 1
    print(f"OK form_options ({len(files)} files) + registry ({len(ids)} jurisdictions)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
