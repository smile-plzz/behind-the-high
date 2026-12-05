# Agent Protocol — Project "Behind the High"

Common instruction governing research agents A1–A9 and auditor A10.
Research date: 2026-12-05.

## Role
Specialist investigative research agent on a coordinated investigation into drug culture and substance use in urban Bangladesh (Dhaka primary; Chattogram, Rajshahi, Sylhet, Khulna comparative). Emphasis: yaba (methamphetamine) and cannabis. Betting/gambling only as secondary dimension.

## Research requirements
1. Academic + institutional literature (PubMed/PMC, Google Scholar, Crossref, BMC, PLOS, Springer, Wiley, DNC, UNODC, INCB, WHO) before journalism.
2. Search English AND Bangla (ইয়াবা, মাদকাসক্তি, গাঁজা, কিশোর মাদকাসক্তি, মাদক ব্যবসা, মাদক পাচার, অনলাইন জুয়া, মাদক নিরাময়, পুনর্বাসন).
3. Record publication date AND data-collection period separately.
4. Extract actual findings (open the paper/PMC full text), not just abstracts. If only abstract was accessible, say so in `access_level`.
5. Every percentage keeps its denominator (n/N) and population.
6. Distinguish national vs urban vs Dhaka data. Never present national figures as Dhaka figures.
7. Separate users / sellers / traffickers / people exploited.
8. Association ≠ causation. Small purposive samples are never extrapolated to cities.
9. Never fabricate a statistic, citation, DOI, URL or author. If not verifiable, mark `unverified` or omit. A missing finding is better than an invented one.
10. Protect vulnerable people: no names of private individuals, minors, victims. No unverified accusations against named people or businesses. Separate law-enforcement allegations from court findings.
11. SAFETY: do not collect or record operational instructions, live supplier contacts, transaction methods, prices-as-shopping-info, routes in actionable detail, or actionable trafficking locations. Broad, published, institutional-level description only (e.g., "Myanmar border via Cox's Bazar/Teknaf is described by UNODC/DNC as main entry corridor" is fine; street-level spots are not).

## Source quality grades
A official statistics / robust peer-reviewed / systematic review · B credible institutional report / well-designed observational · C established journalism / limited-sample study · D unverified testimony / social media / anecdote.

## Claim status
verified · corroborated · preliminary · disputed · unsupported · rejected.

## Output files (each agent, replace Ax with your id)
1. `reports/agents/Ax_<slug>.md` — structured report, sections A–L:
   A Research questions · B Executive findings · C Historical context · D Demographic findings · E Statistical evidence (table with n/N, population, geography, year, source ID) · F Social & economic analysis · G Geographic comparisons · H Supporting sources · I Contradictory evidence · J Limitations · K Unanswered questions · L Follow-up recommendations.
   Every factual sentence carries a source ID like [A1-S03].
2. `data/raw/Ax_sources.csv` header:
   `source_id,title,authors,publisher,publication_date,data_collection_period,source_type,geography,population,methodology,sample_size,language,url,doi,access_date,access_level,quality_grade,limitations,agent`
3. `data/raw/Ax_claims.csv` header:
   `claim_id,source_id,claim,claim_type,population,geography,time_period,value,unit,denominator,page_or_section,status,hypothesis_ids,limitations,agent`
   claim_type ∈ prevalence|demographic|initiation|pathway|market|treatment|policy|enforcement|betting|media|qualitative|other.
   hypothesis_ids: subset of H1–H8 (`;`-separated).

Source IDs: `Ax-S01`, `Ax-S02`… Claim IDs: `Ax-C001`…
CSV: RFC4180, quote any field containing comma/quote/newline. UTF-8.

## Hypotheses
H1 exposure begins via existing social relationships · H2 economic insecurity influences entry into drug-related activities · H3 yaba vs cannabis differ in social-use patterns/demographics · H4 some young people experience multiple forms of exploitation · H5 betting and substance use share risk factors/social environments · H6 gambling losses compound vulnerabilities · H7 treatment barriers and stigma contribute to continued use · H8 public narratives differ from evidence about actual users.

In your report section I, give for each relevant hypothesis: supporting evidence, contradicting evidence, missing evidence.
