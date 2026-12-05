-- Behind the High — evidence database schema (PostgreSQL / SQLite compatible)
-- Load: see scripts/build_db.py (builds data/evidence.sqlite from data/raw/*.csv)

CREATE TABLE sources (
  source_id              TEXT PRIMARY KEY,
  title                  TEXT NOT NULL,
  authors                TEXT,
  publisher              TEXT,
  publication_date       TEXT,          -- date of publication
  data_collection_period TEXT,          -- date of underlying data (kept separate)
  source_type            TEXT,
  geography              TEXT,
  population             TEXT,
  methodology            TEXT,
  sample_size            TEXT,
  language               TEXT,
  url                    TEXT,
  doi                    TEXT,
  access_date            TEXT,
  access_level           TEXT,          -- full_text | abstract_only | secondary_report | unverified
  quality_grade          TEXT CHECK (quality_grade IN ('A','B','C','D')),
  limitations            TEXT,
  agent                  TEXT,
  audit_status           TEXT DEFAULT 'pending'
);

CREATE TABLE claims (
  claim_id        TEXT PRIMARY KEY,
  source_id       TEXT REFERENCES sources(source_id),
  claim           TEXT NOT NULL,
  claim_type      TEXT,
  population      TEXT,
  geography       TEXT,
  time_period     TEXT,
  value           TEXT,
  unit            TEXT,
  denominator     TEXT,                 -- required for every percentage
  page_or_section TEXT,
  status          TEXT CHECK (status IN ('verified','corroborated','preliminary','disputed','unsupported','rejected')),
  hypothesis_ids  TEXT,
  limitations     TEXT,
  agent           TEXT
);

CREATE TABLE hypotheses (
  hypothesis_id TEXT PRIMARY KEY,
  statement     TEXT,
  priority      TEXT,
  verdict       TEXT,
  confidence    TEXT
);

CREATE TABLE contradictions (
  contradiction_id TEXT PRIMARY KEY,
  claim_a          TEXT,
  claim_b          TEXT,
  description      TEXT,
  resolution       TEXT
);

CREATE TABLE audit_findings (
  audit_id   TEXT PRIMARY KEY,
  target_id  TEXT,      -- source_id or claim_id
  check_type TEXT,
  result     TEXT,
  note       TEXT
);

-- Deliberately NO interviews table populated: this phase is desk research only.
-- Any future interview data must live outside this repo under ethics approval.
