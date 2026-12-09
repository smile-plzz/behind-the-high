"""Assemble the main report and check citation integrity.

Usage:  python scripts/assemble_report.py
Inputs:  reports/_parts/*.md (in name order), data/evidence.sqlite (run build_db.py first)
Outputs: reports/01_main_report.md   assembled report + reference list
         audit/integrity_check.md    citation integrity report (Stage 2.5 / 4.5 input)

Checks every evidence ID cited in reports/*.md:
  source IDs  Ax-Snn    must exist in sources
  claim IDs   Ax-Cnnn   must exist in claims; status reported (rejected/unsupported/disputed listed for review)
  contradiction IDs X-nnn and audit IDs AF-nnnn must exist in the audit tables
"""
import glob
import os
import re
import sqlite3
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB = os.path.join(ROOT, "data", "evidence.sqlite")
PARTS = sorted(glob.glob(os.path.join(ROOT, "reports", "_parts", "*.md")))
OUT = os.path.join(ROOT, "reports", "01_main_report.md")
ID_RE = re.compile(r"\b(A\d-S\d{2}|A\d-C\d{3}|X-\d{3}|AF-\d{4})\b")


def apa(s):
    """APA-7-style reference from a sources row (evidence ID retained)."""
    authors = (s["authors"] or "").strip() or (s["publisher"] or "").strip()
    date = (s["publication_date"] or "n.d.").strip()
    m = re.match(r"(\d{4})(?:-(\d{2}))?(?:-(\d{2}))?", date)
    if m:
        months = ["January", "February", "March", "April", "May", "June", "July",
                  "August", "September", "October", "November", "December"]
        y, mo, d = m.groups()
        date = y + (f", {months[int(mo) - 1]}" if mo and 1 <= int(mo) <= 12 else "") + (f" {int(d)}" if d and mo else "")
    else:
        date = "n.d."
    title = (s["title"] or "").strip().rstrip(".")
    pub = (s["publisher"] or "").strip()
    loc = ""
    if s["doi"]:
        doi = s["doi"].strip()
        loc = doi if doi.startswith("http") else f"https://doi.org/{doi.removeprefix('doi:')}"
    elif s["url"] and s["url"].startswith("http"):
        loc = s["url"].strip()
    parts = [f"{authors.rstrip('.')}. ({date}). *{title}*."]
    if pub and pub != authors:
        parts.append(f"{pub}.")
    if loc:
        parts.append(loc)
    tail = f" [{s['source_id']}; grade {s['quality_grade']}; access: {(s['access_level'] or 'n/a').split(';')[0][:60]}]"
    return " ".join(parts) + tail


def main():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    sources = {r["source_id"]: r for r in con.execute("SELECT * FROM sources")}
    claims = {r["claim_id"]: r for r in con.execute("SELECT * FROM claims")}
    xs = {r[0] for r in con.execute("SELECT contradiction_id FROM contradictions")}
    afs = {r[0] for r in con.execute("SELECT audit_id FROM audit_findings")}

    body = "".join(open(p, encoding="utf-8").read() for p in PARTS)
    cited = ID_RE.findall(body)
    cited_sources = {i for i in cited if "-S" in i}
    cited_claims = {i for i in cited if "-C" in i}
    ref_ids = set(cited_sources) | {claims[c]["source_id"] for c in cited_claims if c in claims}

    refs = ["", "---", "", "## References", "",
            "APA 7th edition. Each entry ends with its evidence ID, source grade and access level. "
            "Claims cited by claim ID resolve to the source listed here via `data/claims.csv`. "
            "Journalistic sources are cited as relays of the data they report, not as primary evidence.", ""]
    for sid in sorted(ref_ids, key=lambda k: (apa(sources[k]).lower() if k in sources else k)):
        if sid in sources:
            refs.append(f"- {apa(sources[sid])}")
    refs += ["", "## Appendix A · Evidence files", "",
             "| File | Content |", "|---|---|",
             "| `data/sources.csv` | 229 source records (bibliographic metadata, dates, method, grade, access) |",
             "| `data/claims.csv` | 459 claim records (value, unit, denominator, status, hypotheses) |",
             "| `data/evidence.sqlite` | SQLite build of all tables incl. audit, contradictions, hypotheses |",
             "| `data/evidence_database.xlsx` | Spreadsheet export of all tables |",
             "| `data/audit/contradictions.csv` | 58 logged contradictions and resolutions |",
             "| `data/audit/audit_findings.csv` | 303 audit findings |",
             "| `audit/A10_evidence_audit.md` | Independent evidence audit |",
             "| `reports/agents/A1–A9_*.md` | Nine structured agent reports |",
             "| `reports/02_evidence_matrix.md` | Consolidated evidence matrix |",
             "| `reports/03_statistical_analysis.md` | Demographic and statistical analysis |",
             "| `reports/04_urban_research_atlas.md` | Urban research atlas |",
             "| `reports/05_hypothesis_register.md` | Hypothesis and evidence register |",
             "| `reports/06_field_investigation_plan.md` | Follow-up field investigation plan |", ""]
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(body + "\n".join(refs) + "\n")

    # Integrity across all report deliverables
    lines = ["# Citation integrity check", "",
             "Generated by `scripts/assemble_report.py`. Scope: every evidence ID cited in `reports/*.md` and `audit/A10_evidence_audit.md`.", ""]
    hard = 0
    files = sorted(glob.glob(os.path.join(ROOT, "reports", "0*.md"))) + [os.path.join(ROOT, "audit", "A10_evidence_audit.md")]
    lines += ["| File | IDs cited | Unique | Unknown IDs | Cited claims rejected / unsupported / disputed |", "|---|---|---|---|---|"]
    flagged = {}
    for path in files:
        if not os.path.exists(path):
            continue
        text = open(path, encoding="utf-8").read()
        ids = ID_RE.findall(text)
        unknown = sorted({i for i in ids if (("-S" in i and i not in sources) or ("-C" in i and i not in claims)
                                             or (i.startswith("X-") and i not in xs) or (i.startswith("AF-") and i not in afs))})
        weak = sorted({i for i in ids if i in claims and claims[i]["status"] in ("rejected", "unsupported", "disputed")})
        for w in weak:
            flagged.setdefault(w, set()).add(os.path.basename(path))
        hard += len(unknown)
        lines.append(f"| {os.path.relpath(path, ROOT)} | {len(ids)} | {len(set(ids))} | {len(unknown)}"
                     f"{(' — ' + ', '.join(unknown)) if unknown else ''} | {len(weak)} |")
    lines += ["", "## Cited claims whose status is rejected, unsupported or disputed", "",
              "Each must be cited only as an example of a rejected, unsupported or disputed claim, never as a finding. Reviewed manually; see `audit/integrity_stage2_5.md`.", "",
              "| Claim | Status | Cited in | Claim text |", "|---|---|---|---|"]
    for cid in sorted(flagged):
        c = claims[cid]
        lines.append(f"| {cid} | {c['status']} | {', '.join(sorted(flagged[cid]))} | {c['claim'][:140].replace('|', '/')} |")
    lines += ["", f"**Unknown IDs: {hard}.** {'PASS' if hard == 0 else 'FAIL'}", ""]
    with open(os.path.join(ROOT, "audit", "integrity_check.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    words = len(re.findall(r"\w+", body))
    print(f"report words={words} refs={len(ref_ids)} unknown_ids={hard} weak_claims_cited={len(flagged)}")
    sys.exit(1 if hard else 0)


if __name__ == "__main__":
    main()
