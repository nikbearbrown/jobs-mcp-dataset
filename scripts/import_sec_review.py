"""Import only verified SEC registry identity fields from the pinned review checkout."""
import argparse
import copy
import json
import re
import subprocess
from collections import Counter, defaultdict
from pathlib import Path

CHECKED = {"source_checked", "reviewed"}
SOURCE_ID = "sec-ticker-exchange"
SOURCE_URL = "https://www.sec.gov/files/company_tickers_exchange.json"
REVIEW_REV = "de1fea4171a9ccc51dd69267434788b6dea5291f"


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def get(record, path):
    for part in path.split("."):
        record = record[part]
    return record


def normalized_name(name):
    words = re.findall(r"[a-z0-9]+", name.casefold())
    while words and words[-1] in {"inc", "incorporated", "corp", "corporation", "co", "company", "ltd", "limited", "llc", "plc", "holdings", "group"}:
        words.pop()
    return " ".join(words)


def checked_ciks(row):
    return [x for x in row.get("external_ids", []) if x.get("scheme") == "sec_cik"
            and re.fullmatch(r"\d{10}", x.get("identifier") or "")
            and x.get("review_status") in CHECKED]


def import_records(dataset, review):
    actual = subprocess.check_output(["git", "-C", str(review), "rev-parse", "HEAD"], text=True).strip()
    if actual != REVIEW_REV or subprocess.check_output(["git", "-C", str(review), "status", "--porcelain"], text=True).strip():
        raise ValueError("Review input must be the clean pinned revision.")
    root = dataset / "records"
    records = {p: read(p) for p in sorted(root.rglob("*.json"))}
    sources = read(dataset / "sources.json")
    sec = read(review / "sources/registry.json")[SOURCE_ID]
    if sec["url"] != SOURCE_URL or (SOURCE_ID in sources and sources[SOURCE_ID] != sec):
        raise ValueError("SEC registry reference conflicts.")
    template = read(dataset / "templates/company.json")
    indexed = defaultdict(set)
    for row in records.values():
        if row["record_type"] != "nonprofit_extension":
            rid = row.get("organization_id") or row["entity_id"]
            indexed["id",rid].add(rid)
            if row["record_type"] == "organization":
                for alias in row.get("aliases", []):
                    if alias.get("review_status") in CHECKED and alias.get("name"):
                        indexed["name",normalized_name(alias["name"])].add(rid)
                for field in ("display_name","legal_name"):
                    name = row.get(field, {}).get("value")
                    if name:
                        indexed["name",normalized_name(name)].add(rid)
                for cik in checked_ciks(row):
                    indexed["cik",cik["identifier"]].add(rid)

    def sec_evidence(claim, cik):
        return claim.get("review_status") in CHECKED and bool(claim.get("evidence")) and all(
            e.get("source_id") == SOURCE_ID and cik in (e.get("locator") or "") for e in claim["evidence"])

    added, held = [], []
    for src in sorted((review/"review-data/v0.2/profiles/organizations/companies").glob("sec-*/record.json")):
        original = read(src)
        rid = original["organization_id"]
        ciks = checked_ciks(original)
        name = original["display_name"].get("value")
        if len(ciks) != 1 or not name:
            held.append({"id":rid,"reason":"missing uniquely verified CIK or name"})
            continue
        cik = ciks[0]["identifier"]
        normalized = normalized_name(name)
        if not normalized or rid != f"sec-{int(cik)}" or not sec_evidence(ciks[0], cik) or not sec_evidence(original["display_name"], cik):
            held.append({"id":rid,"reason":"registry provenance or stable ID gate failed"})
            continue
        matches = indexed["cik",cik] | indexed["name",normalized] | indexed["id",rid]
        if matches:
            held.append({"id":rid,"reason":"already present or possible duplicate; no merge","existing_ids":sorted(matches)})
            continue
        row = copy.deepcopy(template)
        row["organization_id"] = rid
        for field, value in (("display_name",original["display_name"]),("external_ids",ciks)):
            row[field] = copy.deepcopy(value)
            row["value_status"][field] = "populated"
        # SEC registry display name does not prove legal name, founding, hiring, or employer status.
        d = "SEC EDGAR registrant. This record does not establish employer status or an open job."
        row["description"] = dict(row["display_name"],value=d)
        row["value_status"]["description"] = "populated"
        path = root / "organizations" / "companies" / rid / "record.json"
        records[path] = row
        indexed["id",rid].add(rid)
        indexed["name",normalized].add(rid)
        indexed["cik",cik].add(rid)
        added.append({"id":rid,"cik":cik,"fields":["display_name","external_ids","description"]})
        write(path,row)
    if added:
        sources[SOURCE_ID] = sec
    write(dataset/"sources.json",sources)
    ordered = [(str(p.relative_to(root)),row) for p,row in sorted(records.items())]
    counts = Counter()
    coverage=defaultdict(lambda:defaultdict(Counter))
    for _,row in ordered:
        family=row.get("organization_type",row["record_type"]).replace("_","-")
        counts[family]+=1
        for field,status in row["value_status"].items():
            get(row,field)
            coverage[family][field][status]+=1
    manifest=read(dataset/"manifest.json")
    manifest.update(snapshot_date="2026-12-17",record_count=len(ordered),records_by_type=dict(sorted(counts.items())),source_count=len(sources),
                    paths=[path for path,_ in ordered])
    write(dataset/"manifest.json",manifest)
    write(dataset/"coverage.json",coverage)
    (dataset/"records.jsonl").write_text("".join(json.dumps(row,ensure_ascii=False,separators=(",",":"))+"\n" for _,row in ordered))
    return {"input_public_commit":"d16542f22bb03626d40b7a7e054f64c82823bf7f","review_commit":actual,"source":SOURCE_URL,"new_records":added,"held_records":held,"record_count":len(ordered)}


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("dataset",type=Path)
    p.add_argument("review",type=Path)
    p.add_argument("receipt",type=Path)
    args=p.parse_args()
    report=import_records(args.dataset,args.review)
    write(args.receipt,report)
    print(f"{len(report['new_records'])} new; {len(report['held_records'])} held; {report['record_count']} total.")
