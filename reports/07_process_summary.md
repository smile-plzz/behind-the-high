# Stage 6 · Process Summary

Project: *Behind the High* · Pipeline: ARS academic-pipeline (full / direct mode) · 5–9 December 2026

## 1. What was done

| Stage | Output | Notes |
|---|---|---|
| 1 Research | 9 agent reports (`reports/agents/`), 229 sources, 459 claims | English and Bangla; desk research only |
| 1 A10 audit | `audit/A10_evidence_audit.md`, 303 findings, 58 contradictions | 90 claim statuses downgraded; baselines verified with corrections |
| 1 Synthesis | `reports/02_evidence_matrix.md`, `reports/05_hypothesis_register.md`, `data/hypotheses.csv` | H1–H8 assessed |
| 2 Write | `reports/01_main_report.md` (assembled from `reports/_parts/` by `scripts/assemble_report.py`) | ~12,000 words, 6 figures, 147 references |
| 2.5 Integrity | `audit/integrity_check.md`, `audit/integrity_stage2_5.md` | 0 unresolved IDs; 2 semantic fixes |
| 3 Review | `reports/review/review_round1.md` | Minor revision, 12 comments |
| 4 Revise | 6 changes applied | See review table |
| 3′ Re-review | `reports/review/re_review_round2.md` | Accept; 4′ not required |
| 4.5 Final integrity | `audit/integrity_stage2_5.md` §6 | Pass |
| 5 Finalize | `reports/final/` (DOCX, LaTeX, HTML, PDF), `data/evidence_database.xlsx` | Pandoc 3.9 via pypandoc_binary; PDF via Edge headless (LaTeX engine not installed; `.tex` provided for compilation elsewhere) |
| 6 Process summary | this file | |

## 2. Rebuild

```
python scripts/build_db.py          # merge CSVs, load audit + hypotheses, validate
python scripts/make_charts.py       # figures
python scripts/assemble_report.py   # main report + citation integrity check
python scripts/export_package.py    # DOCX / TEX / HTML / PDF / XLSX
```

## 3. Key methodological decisions

1. Baseline figures from the brief were treated as claims to verify, not facts; four were not reproducible (3.58%, 1.35%, 5,351, 3,468) and 8.3 million was superseded.
2. Multiple outlets relaying one press event count as one source.
3. For H8, journalism is primary evidence of the narrative, tested against grade A/B sources.
4. No figure was modelled; derived shares are labelled.
5. Report length follows the evidence rather than the 40–70 page target.

## 4. Acceptance checklist (mandate §12)

| Criterion | Status |
|---|---|
| All nine research assignments completed | Done |
| Primary-source bibliography established | Done (229 sources; 147 cited in report) |
| Claim-level evidence database populated | Done (459 claims; SQLite, CSV, XLSX) |
| National and urban statistics distinguished | Done |
| Yaba and cannabis investigations completed | Done |
| Youth entry-pathway analysis completed | Done (§6; register H1, H2, H4) |
| Betting hypotheses evaluated | Done (§8.4; not established) |
| Independent evidence audit completed | Done |
| Final report and appendices produced | Done (00–07) |

## 5. Known limitations of the process

- Review panel was internal to the pipeline, not external peer review.
- The 2025 national study's primary report remained unavailable throughout.
- Legal check of §9.4 against the 2026 amendment done from press and parliamentary coverage (9 Dec 2026): amendment concerns digital drug trading; no reported change to personal-use or treatment provisions. Statute text itself not accessed: on 9 Dec 2026 bdlaws.minlaw.gov.bd indexes no 2026 acts, bgpress.gov.bd does not resolve, and the dpp.gov.bd acts list did not load.
- Recommended before external publication: an external expert read by a Bangladeshi addiction researcher, and a lawyer's confirmation against the gazetted text (bdlaws.minlaw.gov.bd, Act 101 of 2026).
