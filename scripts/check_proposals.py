"""Validate proposal shape and one-family/one-field scope; not the facts."""
import argparse
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

root = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser(description=__doc__)
p.add_argument("file", type=Path)
args = p.parse_args()
schema = json.loads((root / "proposals" / "proposal.schema.json").read_text())
validator = Draft202012Validator(schema, format_checker=FormatChecker())
fields, seen, revisions = set(), set(), set()
for i, line in enumerate(args.file.read_text().splitlines(), 1):
    if not line.strip():
        continue
    try:
        row = json.loads(line)
        validator.validate(row)
        fields.add((row["record_family"], row["field_path"]))
        revisions.add(row["base_commit"])
        key = (row["record_path"], row["field_path"], row["source"]["url"], row["source"]["locator"])
        if key in seen:
            raise ValueError("duplicate source/field proposal")
        seen.add(key)
    except Exception as e:
        p.exit(1, f"Line {i}: invalid proposal ({type(e).__name__}): {e.message if hasattr(e, 'message') else e}\n")
if not seen or len(fields) != 1 or len(revisions) != 1:
    p.exit(1, "Use a nonempty batch for one revision, family and field.\n")
print(f"{len(seen)} candidate lines pass format checks. Sources and claims remain unverified.")
