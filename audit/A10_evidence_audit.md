# A10: Independent Evidence Audit

Auditor: A10 · Audit date: 2026-12-07 (report compiled 2026-12-09) · Inputs: `data/raw/A1–A9_*.csv`, `reports/agents/A1–A9_*.md`
Audit tables: `data/audit/audit_findings.csv` (303 findings) · `data/audit/contradictions.csv` (58 contradictions) · loaded into `data/evidence.sqlite` by `scripts/build_db.py`.

This report answers the A10 question from the mandate: **which conclusions are actually supported?** It does not add new findings. It checks the nine agents' sources and claims, recalibrates claim status, logs contradictions, and records what may and may not be said in the final report.

---

## 1. What was audited

| Check | Findings | Result breakdown |
|---|---|---|
| Primary spot-check (source re-opened and figures re-read) | 45 | pass 31 · corrected 9 · flagged 4 · downgraded 1 |
| Claim-status calibration (status vs source grade, access and independence) | 148 | downgraded 90 · pass 49 · corrected 8 · flagged 1 |
| Duplicate / non-independent sources across agents | 45 | flagged 45 (canonical row named in each) |
| Date fields (publication vs data-collection date) | 42 | flagged 41 · pass 1 |
| Derived figures (agent arithmetic) | 11 | pass 9 · corrected 1 · downgraded 1 |
| Baseline verification (the three brief baselines) | 3 | corrected 3 (verified with corrections) |
| Other corrections (tags, legal wording, totals) | 2 + 3 | corrected |
| Denominator | 1 | corrected |
| Privacy | 2 | corrected 1 · pass 1 |
| Operational safety | 4 | pass 3 · flagged 1 |
| **Total** | **303** | |

Coverage: 110 of 229 source rows have at least one audit finding; all 459 claims were included in the status-calibration pass (by rule) and 148 received an individual finding. Every agent's high-impact headline figures were re-read at source where the source could be opened.

## 2. Effect of the audit on the database

| Measure | Pre-audit | Post-audit |
|---|---|---|
| Source grades | A 14 · B 62 · C 141 · D 12 | A 14 · B 48 · C 156 · D 11 |
| verified | 113 | 79 |
| corroborated | 102 | 68 |
| preliminary | 204 | 269 |
| disputed | 17 | 20 |
| unsupported | 22 | 22 |
| rejected | 1 | 1 |

Main reasons for downgrades:

1. **Corroboration that was not independent (39 corroborated→preliminary).** Several outlets relaying the same 25 January 2026 press event, or the same DNC handout, were counted as corroboration. The audit treats them as one source (canonical row named in each `duplicate_source` finding; 45 duplicate rows).
2. **"Verified" claims resting on grade-C sources or abstracts (30 verified→preliminary).** A claim can only be *verified* if the supporting passage was read in a credible source. Abstract-only access (41 sources) caps a claim at *preliminary* unless the figure is confirmed elsewhere.
3. **Survey and NGO reports re-graded B→C (16).** Limited-sample, non-probability or unpublished-method reports were graded C under the mandate's rule ("limited-sample studies").

Post-audit, 206 of 459 claims (45%) are *preliminary* claims on grade-C sources. That is the honest shape of this evidence base: a small core of verified academic and official evidence, surrounded by a large body of journalism and small studies.

## 3. The three baseline claims in the brief

| Baseline claim | Audit outcome | What the final report may say |
|---|---|---|
| **National study: ~8.3 million users; 4.88%; cannabis 3.58%; methamphetamine 1.35%; 13 districts / 26 upazilas / 8 divisions; n=5,351; 3,468 identified users** | **Partly verified.** Study, design (NSUM; BMU + RMCL under DNC supervision; Feb–Jun 2025; 13 districts, 26 upazilas, 8 divisions) and headline total verified in independent outlets [A1-S01][A1-S03][A1-S04][A1-S05]. 8.3 million is the superseded June 2025 pre-release (16 districts) [A1-S06]; the disseminated figure is 81,94,651. 4.88% is reported but reproduces only from 8.3m/169.83m, not from 8.19m (=4.83%). 3.58% and 1.35% are **not published anywhere accessed**; they are derived shares. 5,351 and 3,468 were **found in no source** (English or Bangla); the only reported respondent n is 5,280. Primary report not public. | "About 8.2 million people (81,94,651) were estimated to use illegal drugs (NSUM, fieldwork Feb–Jun 2025; reported as 4.88% of the population, base unpublished)." Cannabis ~61 lakh and yaba ~22.9 lakh users as counts. Never "3.58%"/"1.35%" as published; never 5,351/3,468. National, not Dhaka. |
| **PLOS ONE, 10 Aug 2026: 1,016 people involved in drug selling in Dhaka** | **Verified with corrections.** Rokonuzzaman et al., *PLOS ONE* 21(8):e0349429, doi:10.1371/journal.pone.0349429. n=1,016 of 1,315 approached; purposive then snowball; fieldwork 23 Apr 2023–5 Feb 2024 [A2-S01][A4-S01]. Paper's own term is "drug trafficking"; eligibility = currently selling or distributing. Tables re-read in Europe PMC XML: A2's values are exact; A4's "sex split unreadable" limitation lifted. Text says coercion was "important" for children, but Table 3 gives 3.0% (n=278) [X-023]. | Seller population only; descriptive; cannot estimate prevalence of selling or use in Dhaka; never "women/children dominate Dhaka's drug trade". |
| **2024 Rajshahi study, 37 students: betting, losses, distress, drug addiction** | **Verified as a publication; low evidentiary weight.** Hosain et al., *IJRSI* 11(6):14–20, 27 Jun 2024, doi:10.51244/IJRSI.2024.1106002 [A7-S01]. All 37 male bettors, snowball sample, no comparison group, no validated instruments, no data dates. "Drug addiction" = any reported use including 9 chain smokers (tobacco); non-tobacco use 23/37; cannabis 13/37; yaba not a category; "to cope" claim has no data [X-052]. | "Among 37 male student bettors recruited by snowball sampling, 23 reported non-tobacco substance use; addiction was not measured." Research lead, not evidence of association. |

## 4. Contradiction register (summary)

58 contradictions are logged in `data/audit/contradictions.csv`. They fall into five groups:

| Group | IDs | Resolution rule |
|---|---|---|
| **National survey figures** (totals, %, n, geography, heroin/codeine counts, NIMH "36 lakh") | X-002, X-004, X-008, X-019–X-022, X-038, X-039 | Use disseminated Jan 2026 figures; retire 8.3m except as pre-release; omit heroin/codeine counts (≈tenfold conflict, likely unit error); never place NIMH 2017–18, NMHS 2018–19 and NSUM 2025 on one trend line. |
| **Seizure figures** | X-005–X-007, X-031 | Use 53.1m (2021), 45.87m (2022) yaba; ice 2022 "roughly 100–130 kg (sources differ)"; seizures measure enforcement as well as supply and are never combined with prevalence. |
| **Within-study errors** (PLOS ONE coercion text vs table; Rajshahi 86%; student 29% vs 34%; aOR 2.11/2.19/2.20; 18.5/18.6%) | X-018, X-023, X-026, X-052, X-055, X-057 | Use table values and counts, not text summaries. |
| **Artefacts of design or population** (top first-use reason; family history; street-child prevalence; income gradient; availability; treatment top drug) | X-009, X-010, X-027, X-029, X-030, X-042–X-045, X-053, X-054 | Not true contradictions; report each figure with its population, format and n; never rank across studies. |
| **Enforcement, legal and rights claims** (trafficker lists; 466 vs 424; surrender 102/101; death-penalty thresholds; 2 kg cannabis; 2026 amendment; acquittal rate; spending) | X-001, X-003, X-012–X-015, X-040, X-041, X-046, X-049 | Lists are unaudited allegations; killings are allegations with no court findings; "2 kg = death" rejected; "amends" not "replaces"; 56.36% acquittal (of 13,376 disposed, Jan 2020–Apr 2025) only. |

Unresolved and to be stated as unresolved: X-001, X-004, X-006, X-009, X-011, X-014, X-017.

## 5. Figures that must not appear as findings

| Figure | Why |
|---|---|
| 3.58% cannabis, 1.35% methamphetamine | Agent-derived (count ÷ 169.83m census population); not published |
| 5,351 respondents; 3,468 identified users | Found in no source |
| 8.3 million as the national result | Superseded pre-release |
| 32.26 lakh heroin / 33.9 lakh codeine users | ~Tenfold conflict with pre-release; implausible against total |
| "36 lakh addicts (NIMH)" | Not in the NIMH report; press extrapolation |
| "86% drug addiction" among Rajshahi bettors | Includes tobacco; addiction not measured |
| "More than 2 kg of cannabis carries the death penalty" | Rejected against NCA 2018 text |
| "30% methamphetamine / 60–70% caffeine" | Traces to a Thai qualitative study, not a laboratory |
| 58% of street children "addicted" | Unverified press figure, no method |
| Women's yaba figures 3 in 5 / 39% / 19% | Three incompatible figures in one article |
| OST retention 14.4%→87% / 98%→29% | Internally inconsistent; source inaccessible |
| Tk 70 million / Tk 70 crore daily spending | Unsourced, tenfold apart |
| "5 of 7 million users hooked on yaba" | Anonymous; contradicted by both national surveys |
| 55% acquittal of 3,698 cases | Year unreliable; use 56.36% instead |

## 6. Privacy and safety audit

- **Privacy.** One correction: the URL of A9-S12 contained a private person's name; URL withheld, publisher-level reference kept, title neutralised [AF-0256]. A full scan of all CSV non-author fields and agent reports found no other names of users, minors, victims or witnesses; named persons are public officials or cited authors; rehabilitation deaths and alleged killings are unnamed; facilities are unnamed [AF-0257].
- **Operational safety.** No prices-as-shopping information, street-level locations, routes, platform handles or transaction methods. Corridor-level descriptions (Myanmar border / Teknaf / Cox's Bazar) match the protocol's permitted example. Study-site neighbourhoods are research sites, not markets [AF-0258]. One flag: an allegation involving a named armed group must remain attributed to officials and anonymous sources, never stated as fact [AF-0260].
- **Allegation vs judicial finding.** All patronage lists, "godfather" lists, rehabilitation-centre abuse cases and crossfire killings are allegations. The only judicial finding in the data is the November 2022 Cox's Bazar verdict against 101 people who surrendered in 2019 [A4-C033].

## 7. Remaining audit limitations

1. The primary report of the 2025 national study is not public; every national figure is press-relayed (grade C), though consistent across independent outlets.
2. 41 sources were abstract-only (BanglaJOL and PMC 403s); claims from them stay preliminary.
3. Four primary spot-checks could not be completed (UNB body not returned; Jagonews 403; BMC Digital Health behind login; A6-S25 inaccessible).
4. 41 date fields remain imprecise (month-only or "per search result"); they do not affect any headline figure.
5. Legal claims about NCA 2018 rest on pre-amendment text; the Narcotics Control (Amendment) Act 2026 should be checked before publication [X-049].
6. The audit did not independently search for new sources; it verifies what the agents found. Gaps in the evidence are therefore gaps of the whole programme (see `reports/05_hypothesis_register.md`).

## 8. Audit verdict

The evidence database is **fit for synthesis with the rules above**. Every claim has a traceable source, every percentage has a denominator or an explicit "base unpublished" label, contradictions are documented rather than overwritten, and user, seller and enforcement data are kept apart. The evidence supports careful, bounded statements about who appears in treatment, seller and student samples and about institutional performance. It does **not** support Dhaka prevalence estimates, substance-specific demographic profiles from population data, or any causal statement about betting and drug use.
