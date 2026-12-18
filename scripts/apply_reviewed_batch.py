"""Apply only reviewer-accepted proposal lines from one batch, then write a receipt.

A batch directory holds proposals.jsonl (proposer) and verdicts.jsonl (separate reviewer),
one verdict per proposal line in the same order. Only lines whose verdict is "accepted" are
applied. Fails closed if the target field is no longer in the state the proposal saw, if a
new record would collide with an existing ID, or if a reference does not resolve.

Modes:
  new_role    proposed_value = {"new_record": true, "display_name", "relations", "facts.mapping_basis"}
  set         proposed_value is the field's value (scalar, object or list of strings)
  append      proposed_value is a list of items for a list field (external_ids, aliases, ...);
              each item gets the line's evidence and review_status
"""
import argparse
import copy
import json
from pathlib import Path

repo = Path(__file__).resolve().parents[1]
dataset = repo / "dataset"
CHECKED = "source_checked"


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def jsonl(path):
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def parent_and_key(record, field):
    parts = field.split(".")
    node = record
    for part in parts[:-1]:
        node = node[part]
    return node, parts[-1]


def all_ids():
    ids = set()
    for p in (dataset / "records").rglob("*.json"):
        r = read(p)
        if r["record_type"] != "nonprofit_extension":
            ids.add(r.get("entity_id") or r.get("organization_id"))
    return ids


def apply(args):
    batch = Path(args.batch).resolve()
    proposals = jsonl(batch / "proposals.jsonl")
    verdicts = jsonl(batch / "verdicts.jsonl")
    if len(proposals) != len(verdicts):
        raise SystemExit("verdicts.jsonl must have one line per proposal")
    sources = read(dataset / "sources.json")
    new_sources = read(Path(args.new_sources)) if args.new_sources else {}
    for sid, entry in new_sources.items():
        if sid in sources and sources[sid] != entry:
            raise SystemExit(f"source {sid} already registered with different content")

    source_map = read(Path(args.source_map)) if args.source_map else {}
    def source_for(url, record_id=None):
        if args.source_id:
            return args.source_id
        if record_id in source_map:
            sid = source_map[record_id]
            entry = {**sources, **new_sources}.get(sid)
            if not entry or entry["url"] != url:
                raise SystemExit(f"--source-map entry for {record_id} does not match the proposal URL: {sid} -> {url}")
            return sid
        hits = [k for k, v in {**sources, **new_sources}.items() if v["url"] == url]
        if len(hits) != 1:
            raise SystemExit(f"source URL must match exactly one registry entry: {url} -> {hits}")
        return hits[0]
    used = set()
    ids = all_ids()
    applier_holds = read(Path(args.hold)) if args.hold else {}
    overrides = read(Path(args.locator_override)) if args.locator_override else {}
    extra = read(Path(args.extra_evidence)) if args.extra_evidence else {}
    if set(extra) - {x["record_id"] for x in proposals}:
        raise SystemExit(f"extra evidence for unknown record ids: {sorted(set(extra) - {x['record_id'] for x in proposals})}")
    if set(overrides) - {x["record_id"] for x in proposals}:
        raise SystemExit("--locator-override names records not in this batch")
    unknown = set(applier_holds) - {x["record_id"] for x in proposals}
    if unknown:
        raise SystemExit(f"--hold names records not in this batch: {sorted(unknown)}")
    applied, held, held_by_applier, pending = [], [], [], {}
    for prop, verdict in zip(proposals, verdicts):
        if verdict.get("record_id") != prop["record_id"]:
            raise SystemExit(f"verdict order mismatch at {prop['record_id']}")
        if verdict.get("verdict") != "accepted" or prop["kind"] == "source_only":
            held.append({"record_id": prop["record_id"], "record_path": prop["record_path"],
                         "verdict": verdict.get("verdict"), "reason": verdict.get("reason")})
            continue
        if prop["record_id"] in applier_holds:
            held_by_applier.append({"record_id": prop["record_id"], "record_path": prop["record_path"],
                                    "verdict": verdict.get("verdict"), "reason": applier_holds[prop["record_id"]]})
            continue
        locator = verdict.get("checked_locator") or prop["source"]["locator"]
        sid = source_for(prop["source"]["url"], prop["record_id"])
        used.add(sid)
        if sid in new_sources:
            sources[sid] = new_sources[sid]
        evidence = [{"source_id": sid, "locator": overrides.get(prop["record_id"], prop["source"]["locator"])}]
        if prop["record_id"] in extra:
            ex = extra[prop["record_id"]]
            if ex["source_id"] not in sources and ex["source_id"] not in new_sources:
                raise SystemExit(f"extra evidence cites an unregistered source: {ex['source_id']}")
            if ex["source_id"] in new_sources:
                sources[ex["source_id"]] = new_sources[ex["source_id"]]
            used.add(ex["source_id"])
            evidence.append({"source_id": ex["source_id"], "locator": ex["locator"]})
        path = repo / prop["record_path"]
        field = prop["field_path"]
        if args.mode == "new_role":
            pv = prop["proposed_value"]
            if path.exists() or prop["record_id"] in ids:
                raise SystemExit(f"collision: {prop['record_id']}")
            for rel in pv["relations"]:
                if rel["target_id"] not in ids:
                    raise SystemExit(f"bad reference: {rel['target_id']}")
            row = read(dataset / "templates" / "role.json")
            row["entity_id"] = prop["record_id"]
            row["display_name"] = {"value": pv["display_name"], "evidence": evidence, "review_status": CHECKED}
            row["facts"]["mapping_basis"] = {"value": pv["facts.mapping_basis"], "evidence": copy.deepcopy(evidence), "review_status": CHECKED}
            row["relations"] = [dict(rel, evidence=copy.deepcopy(evidence), review_status=CHECKED) for rel in pv["relations"]]
            for f in ("display_name", "facts.mapping_basis", "relations"):
                row["value_status"][f] = "populated"
            ids.add(prop["record_id"])
            pending[path] = row
            applied.append({"record_id": prop["record_id"], "record_path": prop["record_path"],
                            "fields": ["display_name", "facts.mapping_basis", "relations"], "locator": locator})
            continue
        if args.mode == "new_record":
            pv = prop["proposed_value"]
            if path.exists() or path in pending or prop["record_id"] in ids:
                raise SystemExit(f"collision: {prop['record_id']}")
            row = read(dataset / "templates" / f"{pv['template']}.json")
            row["entity_id" if "entity_id" in row else "organization_id"] = prop["record_id"]
            fields = []
            for f, value in pv.get("set", {}).items():
                parent, key = parent_and_key(row, f)
                parent[key]["value"] = value
                parent[key]["evidence"] = copy.deepcopy(evidence)
                parent[key]["review_status"] = CHECKED
                fields.append(f)
            for f, items in pv.get("append", {}).items():
                parent, key = parent_and_key(row, f)
                for item in items:
                    if "target_id" in item and item["target_id"] not in ids:
                        raise SystemExit(f"bad reference: {item['target_id']}")
                    parent[key].append(dict(item, evidence=copy.deepcopy(evidence), review_status=CHECKED))
                fields.append(f)
            for f in fields:
                row["value_status"][f] = "populated"
            ids.add(prop["record_id"])
            pending[path] = row
            applied.append({"record_id": prop["record_id"], "record_path": prop["record_path"], "fields": fields, "locator": locator})
            continue
        row = pending.get(path) or read(path)
        rid = row.get("entity_id") or row.get("organization_id")
        if rid != prop["record_id"]:
            raise SystemExit(f"ID mismatch at {prop['record_path']}")
        if row["value_status"][field] != prop["current_status"]:
            raise SystemExit(f"stale target {rid} {field}: now {row['value_status'][field]}")
        parent, key = parent_and_key(row, field)
        if args.mode == "set":
            node = parent[key]
            refs = prop["proposed_value"] if field.endswith(("prerequisites", "related_skills", "learning_routes")) else []
            if field.endswith(("organization_id", "vendor_id")) and prop["proposed_value"] is not None:
                refs = [prop["proposed_value"]]
            for ref in refs:
                if ref not in ids:
                    raise SystemExit(f"bad reference: {ref}")
            node["value"] = prop["proposed_value"]
            node["evidence"] = evidence
            node["review_status"] = CHECKED
            if "as_of" in node:
                node["as_of"] = None if args.as_of == "none" else (args.as_of or prop["source"].get("effective_date") or prop["source"]["accessed_on"])
                node["verification"] = {"as_of": args.checked_on, "authority": args.authority, "method": args.method}
        elif args.mode == "append":
            existing = parent[key]
            for item in prop["proposed_value"]:
                for ref in item.get("_references", []):
                    if ref not in ids:
                        raise SystemExit(f"bad reference: {ref}")
                item = {k: v for k, v in item.items() if not k.startswith("_")}
                if any({k: v for k, v in e.items() if k not in ("evidence", "review_status")} == item for e in existing):
                    continue
                existing.append(dict(item, evidence=copy.deepcopy(evidence), review_status=CHECKED))
        else:
            raise SystemExit(f"unknown mode {args.mode}")
        row["value_status"][field] = "populated"
        pending[path] = row
        applied.append({"record_id": rid, "record_path": prop["record_path"], "fields": [field], "locator": locator})
    receipt = {
        "receipt": args.receipt_name,
        "checked_on": args.checked_on,
        "input_dataset_commit": proposals[0]["base_commit"] if proposals else None,
        "batch": str(batch.relative_to(repo)),
        "family": proposals[0]["record_family"] if proposals else None,
        "field": proposals[0]["field_path"] if proposals else None,
        "sources": {sid: {"url": sources[sid]["url"], "reuse": sources[sid]["reuse"]} for sid in sorted(used)},
        "source_releases": sorted({x["source"]["release_or_version"] or "not stated" for x in proposals}),
        "review": args.review_note,
        "counts": {"proposed": len(proposals), "accepted_and_applied": len(applied), "held_by_reviewer": len(held),
                   "held_by_applier": len(held_by_applier)},
        "applied": applied,
        "held_by_reviewer": held,
        "held_by_applier": held_by_applier,
        "locator_overrides": overrides,
        "extra_evidence": extra,
        "held_before_review": str(batch.relative_to(repo) / "held.json") if (batch / "held.json").exists() else None,
    }
    # Everything checked; write records, sources and receipt together.
    for path, row in pending.items():
        write(path, row)
    write(dataset / "sources.json", sources)
    write(repo / "receipts" / f"{args.receipt_name}.json", receipt)
    print(f"{len(applied)} applied, {len(held)} held by reviewer, {len(held_by_applier)} held by applier; receipt receipts/{args.receipt_name}.json")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("batch")
    p.add_argument("--mode", required=True, choices=["new_role", "new_record", "set", "append"])
    p.add_argument("--source-id", help="force one registry source for every line")
    p.add_argument("--source-map", help="JSON file {record_id: source_id} choosing the registry source where a URL matches several entries; each must match the line's URL")
    p.add_argument("--new-sources", help="JSON file {source_id: entry} for sources not yet registered")
    p.add_argument("--receipt-name", required=True)
    p.add_argument("--checked-on", required=True)
    p.add_argument("--as-of")
    p.add_argument("--authority")
    p.add_argument("--method")
    p.add_argument("--review-note", required=True)
    p.add_argument("--locator-override", help="JSON file {record_id: locator} replacing the proposer's locator with reviewer-confirmed text")
    p.add_argument("--extra-evidence", help="JSON file {record_id: {source_id, locator}} adding a second evidence entry (for example a geocoder lookup) to that line")
    p.add_argument("--hold", help="JSON file {record_id: reason} of accepted lines the applier holds back")
    apply(p.parse_args())
