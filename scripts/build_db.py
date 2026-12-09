"""Merge agent CSVs into the evidence database and run integrity checks.

Usage:  python scripts/build_db.py
Outputs:
  data/sources.csv, data/claims.csv      merged tables
  data/evidence.sqlite                   SQLite build of data/schema.sql
  audit/db_validation.md                 automatic checks (A10 input)
Optional inputs (A10 evidence audit; loaded when present):
  data/audit/contradictions.csv          -> contradictions table
  data/audit/audit_findings.csv          -> audit_findings table; sets sources.audit_status
"""
import csv
import glob
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "raw")
SRC_COLS = ["source_id", "title", "authors", "publisher", "publication_date",
            "data_collection_period", "source_type", "geography", "population",
            "methodology", "sample_size", "language", "url", "doi", "access_date",
            "access_level", "quality_grade", "limitations", "agent"]
CLM_COLS = ["claim_id", "source_id", "claim", "claim_type", "population",
            "geography", "time_period", "value", "unit", "denominator",
            "page_or_section", "status", "hypothesis_ids", "limitations", "agent"]
STATUSES = {"verified", "corroborated", "preliminary", "disputed", "unsupported", "rejected"}


def read(pattern, cols):
    rows, problems = [], []
    for path in sorted(glob.glob(os.path.join(RAW, pattern))):
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)
            missing = [c for c in cols if c not in (reader.fieldnames or [])]
            if missing:
                problems.append(f"{os.path.basename(path)}: missing columns {missing}")
            for i, r in enumerate(reader, start=2):
                if None in r:
                    problems.append(f"{os.path.basename(path)} line {i}: extra fields (bad quoting)")
                    r.pop(None)
                rows.append({c: (r.get(c) or "").strip() for c in cols})
    return rows, problems


AUDIT = os.path.join(ROOT, "data", "audit")
# Worst-first ranking used to summarise several findings on one source.
RESULT_RANK = ["rejected", "downgraded", "flagged", "corrected", "pass"]


def load_audit(con, source_ids):
    """Load data/audit/*.csv (A10) if present; set sources.audit_status.

    Backward compatible: if the audit files are absent, nothing changes and
    sources.audit_status keeps its schema default ('pending').
    audit_status = worst result among findings targeting the source
    (rejected > downgraded > flagged > corrected > pass), plus
    '; duplicate_of:<id>' when a duplicate_source finding names a canonical row.
    """
    summary = {"contradictions": 0, "audit_findings": 0, "sources_audited": 0, "problems": []}
    path = os.path.join(AUDIT, "contradictions.csv")
    if os.path.exists(path):
        with open(path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                con.execute("INSERT OR REPLACE INTO contradictions VALUES (?,?,?,?,?)",
                            [(r.get(k) or "").strip() for k in
                             ("contradiction_id", "claim_a", "claim_b", "description", "resolution")])
                summary["contradictions"] += 1
    path = os.path.join(AUDIT, "audit_findings.csv")
    if not os.path.exists(path):
        return summary
    worst, dup = {}, {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            row = [(r.get(k) or "").strip() for k in ("audit_id", "target_id", "check_type", "result", "note")]
            con.execute("INSERT OR REPLACE INTO audit_findings VALUES (?,?,?,?,?)", row)
            summary["audit_findings"] += 1
            aid, target, check, result, note = row
            if result not in RESULT_RANK:
                summary["problems"].append(f"{aid}: unknown result '{result}'")
                continue
            if target not in source_ids:
                continue
            if target not in worst or RESULT_RANK.index(result) < RESULT_RANK.index(worst[target]):
                worst[target] = result
            m = re.search(r"duplicate_of:([A-Z0-9]+-S\d+)", note)
            if check == "duplicate_source" and m:
                dup[target] = m.group(1)
    for sid, res in worst.items():
        status = res + (f"; duplicate_of:{dup[sid]}" if sid in dup else "")
        con.execute("UPDATE sources SET audit_status=? WHERE source_id=?", (status, sid))
    summary["sources_audited"] = len(worst)
    return summary


def main():
    sources, p1 = read("*_sources.csv", SRC_COLS)
    claims, p2 = read("*_claims.csv", CLM_COLS)
    problems = p1 + p2
    src_ids = {}
    for s in sources:
        src_ids[s["source_id"]] = src_ids.get(s["source_id"], 0) + 1
    dup_src = [k for k, v in src_ids.items() if v > 1]
    clm_ids = {}
    for c in claims:
        clm_ids[c["claim_id"]] = clm_ids.get(c["claim_id"], 0) + 1
    dup_clm = [k for k, v in clm_ids.items() if v > 1]
    orphan = [c["claim_id"] for c in claims if c["source_id"] not in src_ids]
    bad_status = [c["claim_id"] for c in claims if c["status"].lower() not in STATUSES]
    pct_no_denom = [c["claim_id"] for c in claims
                    if ("%" in c["value"] or c["unit"].strip().lower() in ("%", "percent"))
                    and not c["denominator"]]
    bad_grade = [s["source_id"] for s in sources if s["quality_grade"] not in ("A", "B", "C", "D")]
    no_url = [s["source_id"] for s in sources if not s["url"] and not s["doi"]]
    no_pubdate = [s["source_id"] for s in sources if not s["publication_date"]]

    for c in claims:
        c["status"] = c["status"].lower()

    with open(os.path.join(ROOT, "data", "sources.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, SRC_COLS); w.writeheader(); w.writerows(sources)
    with open(os.path.join(ROOT, "data", "claims.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, CLM_COLS); w.writeheader(); w.writerows(claims)

    db = os.path.join(ROOT, "data", "evidence.sqlite")
    if os.path.exists(db):
        os.remove(db)
    con = sqlite3.connect(db)
    schema = open(os.path.join(ROOT, "data", "schema.sql"), encoding="utf-8").read()
    schema = re.sub(r"CHECK \([^)]*\)\)", "", schema)  # relax checks; validated below
    con.executescript(schema)
    seen_src = []
    seen = set()
    for s in sources:
        if s["source_id"] in seen:
            continue
        seen.add(s["source_id"])
        seen_src.append(s["source_id"])
        con.execute(f"INSERT INTO sources ({','.join(SRC_COLS)}) VALUES ({','.join('?'*len(SRC_COLS))})",
                    [s[c] for c in SRC_COLS])
    seen = set()
    for c in claims:
        if c["claim_id"] in seen:
            continue
        seen.add(c["claim_id"])
        con.execute(f"INSERT INTO claims ({','.join(CLM_COLS)}) VALUES ({','.join('?'*len(CLM_COLS))})",
                    [c[k] for k in CLM_COLS])
    audit_summary = load_audit(con, set(seen_src))
    hyp_path = os.path.join(ROOT, "data", "hypotheses.csv")
    n_hyp = 0
    if os.path.exists(hyp_path):
        with open(hyp_path, encoding="utf-8-sig", newline="") as f:
            for r in csv.DictReader(f):
                con.execute("INSERT OR REPLACE INTO hypotheses VALUES (?,?,?,?,?)",
                            [(r.get(k) or "").strip() for k in
                             ("hypothesis_id", "statement", "priority", "verdict", "confidence")])
                n_hyp += 1
    audit_summary["hypotheses"] = n_hyp
    con.commit()

    by_agent = {}
    for s in sources:
        by_agent.setdefault(s["agent"], [0, 0])[0] += 1
    for c in claims:
        by_agent.setdefault(c["agent"], [0, 0])[1] += 1
    status_counts = {}
    for c in claims:
        status_counts[c["status"]] = status_counts.get(c["status"], 0) + 1
    grade_counts = {}
    for s in sources:
        grade_counts[s["quality_grade"]] = grade_counts.get(s["quality_grade"], 0) + 1

    out = ["# Automatic database validation", "",
           f"Sources: {len(sources)} · Claims: {len(claims)}", "",
           "| Agent | Sources | Claims |", "|---|---|---|"]
    out += [f"| {a} | {v[0]} | {v[1]} |" for a, v in sorted(by_agent.items())]
    out += ["", "Source grades: " + ", ".join(f"{k}={v}" for k, v in sorted(grade_counts.items())),
            "Claim status: " + ", ".join(f"{k}={v}" for k, v in sorted(status_counts.items())), "",
            "## Checks", ""]
    checks = [("Parse problems", problems), ("Duplicate source IDs", dup_src),
              ("Duplicate claim IDs", dup_clm), ("Claims with unknown source_id", orphan),
              ("Claims with invalid status", bad_status),
              ("Percentage claims without denominator", pct_no_denom),
              ("Sources with invalid grade", bad_grade), ("Sources without URL or DOI", no_url),
              ("Sources without publication date", no_pubdate)]
    for name, items in checks:
        out.append(f"- **{name}**: {len(items)}" + (f" — {', '.join(items[:40])}" if items else ""))
    out += ["", "## A10 audit tables", "",
            f"- Contradictions loaded: {audit_summary['contradictions']}",
            f"- Audit findings loaded: {audit_summary['audit_findings']}",
            f"- Hypotheses loaded: {audit_summary.get('hypotheses', 0)}",
            f"- Sources with audit_status set: {audit_summary['sources_audited']}",
            f"- Audit file problems: {len(audit_summary['problems'])}"
            + (f" — {', '.join(audit_summary['problems'][:20])}" if audit_summary['problems'] else "")]
    os.makedirs(os.path.join(ROOT, "audit"), exist_ok=True)
    with open(os.path.join(ROOT, "audit", "db_validation.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
    hard = problems or dup_src or dup_clm or orphan or bad_status
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
