"""Regenerate records.jsonl, manifest.json and coverage.json from dataset/records.

Same ordering and counting rules as the regeneration step in import_sec_review.py.
Run from anywhere; pass the snapshot date of the change being recorded.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "dataset"


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def get(record, path):
    for part in path.split("."):
        record = record[part]
    return record


def regenerate(snapshot_date):
    records = root / "records"
    ordered = [(str(p.relative_to(records)), read(p)) for p in sorted(records.rglob("*.json"))]
    counts = Counter()
    coverage = defaultdict(lambda: defaultdict(Counter))
    for _, row in ordered:
        family = row.get("organization_type", row["record_type"]).replace("_", "-")
        counts[family] += 1
        for field, status in row["value_status"].items():
            get(row, field)
            coverage[family][field][status] += 1
    manifest = read(root / "manifest.json")
    manifest.update(snapshot_date=snapshot_date, record_count=len(ordered),
                    records_by_type=dict(sorted(counts.items())),
                    source_count=len(read(root / "sources.json")),
                    paths=[path for path, _ in ordered])
    write(root / "manifest.json", manifest)
    write(root / "coverage.json", coverage)
    (root / "records.jsonl").write_text("".join(
        json.dumps(row, ensure_ascii=False, separators=(",", ":")) + "\n" for _, row in ordered))
    return len(ordered)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--snapshot-date", required=True)
    args = p.parse_args()
    print(f"{regenerate(args.snapshot_date)} records indexed.")
