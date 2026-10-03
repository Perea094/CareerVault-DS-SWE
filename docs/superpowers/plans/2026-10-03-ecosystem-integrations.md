# Ecosystem Integrations & Architectural Evolution Plan (Hardened & Audited)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate proven open-source solutions (Resume-Matcher technical taxonomy, career-ops holistic evaluation, ai-job-search reviewer loop, JSON Resume schema) while implementing a deterministic ground-truth mechanical gate with per-bullet note citations and normalized unit matching, PII safety guards for tracked files, multi-agent CLI portability (`AGENTS.md` / `CLAUDE.md`), an isolated demo fixture suite, and a historical pipeline funnel tracker with legacy schema backfilling.

**Architecture:** A modular adapter architecture extending CareerVault's verified Python automation suite and Obsidian Markdown core. Core algorithms (context-gated technical taxonomy regex with non-alphanumeric lookaheads, hard-gated eligibility pre-filters with negation parsing, deterministic note-citation integrity checks, and atomic history-based pipeline transitions) are implemented natively with zero circular tests and zero ToS hazards.

**Tech Stack:** Python 3.11+, pytest, pypdfium2, Obsidian Markdown, regex/NLP taxonomy.

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Full legal notices & complete license texts (MIT, Apache 2.0)
├── AGENTS.md                                                 # Canonical universal agent instructions (self-contained)
├── CLAUDE.md                                                 # Claude Code entry point importing AGENTS.md
├── GEMINI.md                                                 # Gemini entry point importing AGENTS.md
├── pytest.ini                                                # Explicit pythonpath for test runner stability
├── requirements.txt                                          # Core lightweight dependencies
├── requirements-optional.txt                                 # Optional scraping extras (python-jobspy)
├── setup_vault.py                                            # Added offline-safe --doctor and isolated --demo setup
├── scripts/
│   ├── check_pii.py                                          # PII detector scanning tracked/staged files with installable hook
│   ├── install_hooks.py                                      # Installs pre-commit hook into .git/hooks/
│   └── verify_integrity.py                                   # Deterministic Ground-Truth auditor (traces bullets to 001-background/)
├── 001-background/
│   ├── contacts/                                             # Networking contacts CRM linked to outreach
│   │   └── .gitkeep
│   └── scripts/
│       └── import_jsonresume.py                              # JSON Resume -> 001-background/ (marks verified: false)
├── 002-cv/
│   └── scripts/
│       └── validate_ats.py                                   # Extended with --job-description context-gated taxonomy matcher
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt with verify_integrity
├── 004-work-opportunities/
│   ├── pipeline-analytics.md                                 # Dedicated analytics note (preserves Kanban structure)
│   └── scripts/
│       ├── scan_opportunities.py                             # Upgraded with hard eligibility gate (negation-aware) + fit scoring
│       ├── prune_opportunities.py                            # Upgraded with GET check, dead-link pruner & 2-strike rule
│       └── pipeline_analytics.py                             # Historical funnel conversion statistics with schema backfill
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI for pytest, verify_integrity & check_pii on fixtures
└── tests/
    ├── fixtures/
    │   ├── demo_vault/                                       # Committed static demo vault (isolated from user data)
    │   ├── demo_resume_valid.md                              # Committed valid test resume with source citations
    │   ├── demo_resume_unverified_metric.md                  # Negative fixture: metric discrepancy
    │   ├── demo_resume_verb_escalation.md                    # Negative fixture: verb escalation
    │   └── demo_resume_unrelated_citation.md                 # Negative fixture: citation to unrelated note
    ├── test_validate_ats.py                                  # Tests for taxonomy overlap & context disambiguation
    ├── test_setup_vault.py                                   # Tests for offline doctor & isolated demo generation
    ├── test_verify_integrity.py                              # Tests for unit normalization, citations & verb gates
    ├── test_check_pii.py                                     # Tests for tracked file scans & hook installation
    ├── test_import_jsonresume.py                             # Tests for JSON Resume mapping with verified: false
    └── test_pipeline_analytics.py                            # Tests for legacy backfill, historical funnel & stale alerts
```

---

## Phase 0: Grounding, Pytest Configuration & Test Fixtures

### Task 0: Pytest Configuration & Fixture Scaffold

**Files:**
- Create: `pytest.ini`
- Create: `tests/fixtures/demo_vault/`
- Create: `tests/fixtures/demo_resume_valid.md`
- Create: `tests/fixtures/demo_resume_unverified_metric.md`
- Create: `tests/fixtures/demo_resume_verb_escalation.md`
- Create: `001-background/contacts/.gitkeep`

- [ ] **Step 1: Create `pytest.ini`**

```ini
[pytest]
testpaths = tests
pythonpath =
    001-background
    002-cv/scripts
    004-work-opportunities/scripts
    .agents/skills/application-tracker/scripts
    scripts
```

- [ ] **Step 2: Create static test fixtures in `tests/fixtures/`**

1. Create `tests/fixtures/demo_vault/projects/cache.md`:
```markdown
---
id: proj-cache
title: Redis Distributed Cache
demo: true
---
Contributed to designing an in-memory caching layer using Redis and Python.
Reduced query latency by 45% across 2,000,000 requests.
```
2. Create `tests/fixtures/demo_resume_valid.md` citing `proj-cache`:
```markdown
- Contributed to designing an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. [src: proj-cache]
```
3. Create `tests/fixtures/demo_resume_unverified_metric.md` (claims 85% instead of 45%):
```markdown
- Contributed to designing an in-memory caching layer using Redis and Python, reducing latency by 85% across 2M requests. [src: proj-cache]
```
4. Create `tests/fixtures/demo_resume_verb_escalation.md` (claims "Architected" instead of "Contributed to"):
```markdown
- Architected in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. [src: proj-cache]
```
5. Ensure `001-background/contacts/.gitkeep` is created.

- [ ] **Step 3: Commit changes**

```bash
git add pytest.ini tests/fixtures/ 001-background/contacts/.gitkeep
git commit -m "chore(test): configure pytest pythonpath and static test fixtures"
```

---

## Phase 1: Portability, Legal & Ground-Truth Verification

### Task 1: Legal Attribution & Verified Upstream Licenses

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md` with complete license texts and explicit modification notices**

Include full license texts, upstream authors, and exact scope:
1. `Resume-Matcher` (Saurabh Rai): Apache 2.0 full text. Explicit note: "Taxonomy dictionaries and technical keyword lists were extracted and adapted into `002-cv/scripts/validate_ats.py`. No vector database or web UI code is copied."
2. `career-ops` (Santiago Fernández de Valderrama, `santifer/career-ops`): MIT License full text. Explicit note: "Holistic evaluation rubrics and diagnostic concepts adapted into `scan_opportunities.py` and `setup_vault.py`."
3. `ai-job-search` (Mads Lorentzen, `MadsLorentzen/ai-job-search`): MIT License full text. Explicit note: "Drafter-Reviewer prompt structure adapted into `.agents/skills/tailored-cv/`."
4. `JSON Resume` (jsonresume.org): MIT License full text.

- [ ] **Step 2: Commit changes**

```bash
git add THIRD_PARTY_LICENSES.md
git commit -m "docs: add verified third-party licenses and explicit adaptation notices"
```

---

### Task 2: Multi-Agent CLI Portability (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)

**Files:**
- Modify: `AGENTS.md` (canonical self-contained instructions)
- Create: `CLAUDE.md` (Claude Code entry point importing `AGENTS.md`)
- Modify: `GEMINI.md` (references canonical `AGENTS.md`)

- [ ] **Step 1: Write canonical `AGENTS.md`**

In `AGENTS.md`:
Full self-contained instructions:
- Core principles (Markdown-first, LaTeX final, Obsidian flat YAML, non-numeric tags, factual integrity).
- Directory overview.
- Universal test command: `pytest tests/ -v` (cross-platform, zero Windows-only `py -3.11`).
- Autonomous skills registry.

- [ ] **Step 2: Create `CLAUDE.md` and reference in `GEMINI.md`**

Both files explicitly import/point to `AGENTS.md` to prevent multi-file documentation drift.

- [ ] **Step 3: Commit changes**

```bash
git add AGENTS.md CLAUDE.md GEMINI.md
git commit -m "fix(agents): establish canonical AGENTS.md with cross-platform CLAUDE.md and GEMINI.md routing"
```

---

### Task 3: Deterministic Ground-Truth Integrity Auditor (`scripts/verify_integrity.py`)

**Files:**
- Create: `scripts/verify_integrity.py`
- Test: `tests/test_verify_integrity.py`

- [ ] **Step 1: Write failing tests in `tests/test_verify_integrity.py`**

Test requirements:
1. `test_valid_resume_passes_audit`: Valid fixture passes with 0 violations.
2. `test_unverified_metric_fails`: 85% vs 45% flags metric discrepancy.
3. `test_unit_normalization`: `2M` matches `2,000,000`; `45%` matches `45 percent`; `$100k` matches `100,000 USD`.
4. `test_verb_escalation_fails`: "Architected" flags escalation when source note says "Contributed to".
5. `test_demo_citation_rejected_in_production`: When `--allow-demo` is NOT set, any citation to a note with `demo: true` fails the audit.
6. `test_unrelated_citation_fails`: If the bullet mentions technologies (e.g., "Kubernetes") that never appear anywhere in the cited note, flag ungrounded claim.

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'verify_integrity'`

- [ ] **Step 3: Implement `scripts/verify_integrity.py`**

Implementation details:
1. **Unit & Number Normalizer**:
   - Parse numbers into canonical float/integer representations.
   - Handle abbreviations: `k` $\to \times 10^3$, `M`/`m` $\to \times 10^6$, `B`/`b` $\to \times 10^9$.
   - Handle percentages (`%` and `percent`).
   - Handle currency symbols (`$` and `USD`).
2. **Verb Tier Hierarchy**:
   - Tier 1 (Leadership): `architected`, `led`, `spearheaded`, `founded`, `directed`, `designed`.
   - Tier 2 (Core Contributor): `built`, `developed`, `implemented`, `engineered`, `optimized`, `created`.
   - Tier 3 (Support/Assistance): `assisted`, `supported`, `contributed`, `helped`, `participated`, `worked on`.
   - Escalation rule: Bullet cannot use a higher tier than the highest verb in the cited note. If source note has NO verbs, max allowed tier is Tier 2.
3. **Citation & Technology Cross-Check**:
   - Bullet must contain `[src: <note_id>]` or `<!-- src: <note_id> -->`.
   - Verify cited note exists in the background repository.
   - Extract technical terms from the bullet; all substantive tech terms must appear in the cited note.
4. **Demo Protection Rule**:
   - If cited note has `demo: true` in YAML frontmatter, reject with `DemoCitationError` unless `--allow-demo` is passed.
5. Emits structured JSON/Markdown audit report and exit code 0 or 1.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/verify_integrity.py tests/test_verify_integrity.py
git commit -m "feat(integrity): implement deterministic ground-truth mechanical gate with unit normalization and verb tiers"
```

---

### Task 4: PII Guard for Tracked & Staged Files (`scripts/check_pii.py` & `install_hooks.py`)

**Files:**
- Create: `scripts/check_pii.py`
- Create: `scripts/install_hooks.py`
- Modify: `.gitignore`
- Test: `tests/test_check_pii.py`

- [ ] **Step 1: Write failing tests in `tests/test_check_pii.py`**

Test requirements:
1. `test_scan_tracked_files_detects_real_secrets`: Detects AWS keys, GitHub tokens, private keys, and formatted SSN in tracked files.
2. `test_templates_and_demo_files_do_not_trigger_pii`: Sample placeholders (`alex.candidate@example.com`, `+1 555 0100`, `City, Country`) do NOT trigger false positives.
3. `test_install_hooks_creates_executable_pre_commit_script`: Verifies that `install_hooks.py` writes `.git/hooks/pre-commit`.

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_check_pii.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `scripts/check_pii.py`, `install_hooks.py`, and `.gitignore`**

1. In `.gitignore`:
   - Ignore `001-background/private/`, `001-background/credentials.*`, `**/*.secret`, `**/*.key`.
2. In `scripts/check_pii.py`:
   - Modes: `--mode staged` (reads `git diff --cached`) and `--mode tracked` (reads `git ls-files` for CI).
   - High-confidence patterns:
     - Private RSA/SSH keys (`BEGIN (?:RSA )?PRIVATE KEY`).
     - API tokens (GitHub `ghp_`, AWS `AKIA`, Slack `xox[baprs]`, generic `api_key = "..."`).
     - Real SSN (`\b(?!000|666|9\d{2})\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b`).
   - Excludes known placeholders from triggering false alarms (`example.com`, `+1 555 0100`, `John Doe`).
3. In `scripts/install_hooks.py`:
   - Copies hook template to `.git/hooks/pre-commit` and makes it executable (`chmod +x` on Unix).

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_check_pii.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/check_pii.py scripts/install_hooks.py .gitignore tests/test_check_pii.py
git commit -m "feat(security): implement PII detector for tracked and staged files with hook installer"
```

---

### Task 5: Context-Gated Technical Taxonomy Matcher (Inspired by Resume-Matcher)

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing tests in `tests/test_validate_ats.py` with adversarial edge cases**

```python
def test_taxonomy_context_gating_and_lookaheads():
    from validate_ats import extract_technical_keywords
    
    # 1. Negative tests: Common prose must NOT trigger short language matches
    prose = "Candidates should go to the office, work on R&D, take Vitamin C, and react to feedback."
    keywords_prose = extract_technical_keywords(prose)
    assert "go" not in keywords_prose
    assert "r" not in keywords_prose
    assert "c" not in keywords_prose
    assert "react" not in keywords_prose

    # 2. Positive tests: Languages with non-alphanumeric punctuation
    tech_jd = "Requirements: C++, C#, Node.js, React.js, Go/Golang, R (programming), Python."
    keywords_tech = extract_technical_keywords(tech_jd)
    assert "c++" in keywords_tech
    assert "c#" in keywords_tech
    assert "node.js" in keywords_tech
    assert "react" in keywords_tech
    assert "go" in keywords_tech
    assert "r" in keywords_tech
    assert "python" in keywords_tech
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_validate_ats.py::test_taxonomy_context_gating_and_lookaheads -v`
Expected: FAIL

- [ ] **Step 3: Implement context-gated taxonomy matcher in `validate_ats.py`**

Implementation details:
1. **Special-Character Lookaheads / Lookbehinds**:
   - `C++`: `(?<![\w#+])C\+\+(?![\w#+])`
   - `C#`: `(?<![\w#+])C#(?![\w#+])`
   - `Node.js`: `(?<!\w)Node(?:\.js)?(?!\w)`
   - `.NET`: `(?<!\w)\.NET(?!\w)`
2. **Context-Gated Disambiguation**:
   - `Go`: Match only `\bGolang\b` OR `\bGo\b` when immediately adjacent to technical keywords/slashes (`Go/Python`, `Go developer`, `Go routine`) or inside technical list delimiters (e.g., `Python, Go, Java`). Never match sentence-initial `Go` followed by prepositions.
   - `R`: Match only `\bR\s*(?:language|programming|script|package|studio)\b` or inside technical skills listings. Explicitly ignore `R&D`.
   - `C`: Match only `\bC\s*(?:programming|language)\b` or `\bC/C\+\+\b`. Explicitly ignore single letter "C".
   - `React`: Match `React\.js`, `ReactJS`, or uppercase `\bReact\b` preceded by frontend context. Reject `react to`.
3. Add `--job-description` flag to `validate_ats.py` outputting matched skills, missing skills, and overlap ratio.
4. Update docstrings and help text: Label accurately as "Technical Taxonomy Keyword Overlap Scanner", not "ATS Validator".

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_validate_ats.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): implement context-gated technical taxonomy matcher with special character lookaheads"
```

---

## Phase 2: Pipeline CRM, Funnel Analytics & Vault Diagnostics

### Task 6: Historical Pipeline Stage Tracking, CRM & Dedicated `pipeline-analytics.md`

**Files:**
- Create: `004-work-opportunities/scripts/pipeline_analytics.py`
- Create: `004-work-opportunities/pipeline-analytics.md` (separate from Kanban)
- Modify: `.agents/skills/application-tracker/scripts/track_application.py`
- Test: `tests/test_pipeline_analytics.py`

- [ ] **Step 1: Write failing tests in `tests/test_pipeline_analytics.py`**

Test requirements:
1. `test_legacy_record_history_backfill`: Records without `history` are safely backfilled from current `pipeline_status` and `date_applied`.
2. `test_funnel_metrics_with_history_and_minimum_sample`: Computes transitions across stages, includes sample size warning when $n < 10$.
3. `test_skipped_stages_handling`: A candidate who moved directly from `applied` to `offer` correctly credits intermediate stages in the reachability model.
4. `test_atomic_write_safety`: Writes to `opportunities.json` via tempfile + `os.replace` to prevent corrupted JSON.

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: FAIL

- [ ] **Step 3: Implement status history tracking, backfill, and separate analytics note**

1. In `track_application.py`:
   - When updating `pipeline_status`, append `{"status": new_status, "date": date_str}` to `history` list.
   - Use atomic write (`tempfile.NamedTemporaryFile` + `os.replace`) when saving `opportunities.json`.
2. In `pipeline_analytics.py`:
   - Auto-backfill legacy records: if `history` is missing, initialize with `[{"status": opp.get("pipeline_status", "wishlist"), "date": opp.get("date_applied", "2026-01-01")}]`.
   - Calculate conversion rates based on stages reached:
     - `Applied`: count of all jobs that reached `applied`.
     - `Interview`: count of all jobs that reached `interview` or `offer`.
     - `Offer`: count of all jobs that reached `offer`.
   - Display absolute numbers alongside rates: `Interview -> Offer: 2 / 5 (40.0%)`.
   - If total applications $< 10$, append: `> [!NOTE] Sample size (N < 10) is too small for statistical significance.`
   - Detect stale applications: `pipeline_status == "applied"` for $> 14$ days without movement.
   - Output to dedicated note: `004-work-opportunities/pipeline-analytics.md` (does NOT touch `application-pipeline.md`).

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/pipeline_analytics.py 004-work-opportunities/pipeline-analytics.md .agents/skills/application-tracker/scripts/track_application.py tests/test_pipeline_analytics.py
git commit -m "feat(pipeline): add history tracking with legacy backfill, atomic writes, and dedicated pipeline-analytics.md"
```

---

### Task 7: Vault Diagnostics Suite (`--doctor`) with Offline-Safe Test Mode

**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing tests in `tests/test_setup_vault.py`**

```python
def test_doctor_offline_deterministic():
    from setup_vault import run_doctor_diagnostics
    # Must run with check_network=False and not make any HTTP calls
    report = run_doctor_diagnostics(check_network=False)
    assert "python" in report
    assert "dependencies" in report
    assert "compilers" in report
    assert report["network_checked"] is False
    assert "required_passed" in report
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_setup_vault.py::test_doctor_offline_deterministic -v`
Expected: FAIL

- [ ] **Step 3: Implement `run_doctor_diagnostics` in `setup_vault.py`**

1. Separate **Required Checks** from **Optional Tooling**:
   - Required: Python $\ge 3.11$, `pytest`, `pypdfium2`, `pdfplumber`.
   - Optional: At least one LaTeX compiler (`tectonic`, `pdflatex`, `xelatex`), Obsidian CLI in PATH (`Obsidian.com`). Optional tools never fail the core diagnostic.
2. Network check:
   - Off by default in programmatic calls (`check_network=False`).
   - Enabled via `--check-network` on the CLI.
3. Emit structured terminal table with clear green/yellow indicators.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_setup_vault.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(setup): implement vault doctor with offline-safe test modes and optional tool separation"
```

---

## Phase 3: Autonomous Intelligence, Fit Scoring & Discovery

### Task 8: Hard-Gated Opportunity Evaluation & Scoring Rubric

**Files:**
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py` with negation handling**

```python
def test_hard_eligibility_negation_handling():
    from scan_opportunities import evaluate_opportunity_holistic
    
    # 1. Negative pattern: "Citizenship NOT required" should NOT disqualify candidate
    opp_sponsor = {
        "company": "Figma",
        "role": "SWE Intern",
        "location": "San Francisco, CA (Citizenship not required, Visa sponsorship available)",
        "terms": "Summer 2027",
        "description": "Python, TypeScript, React"
    }
    result = evaluate_opportunity_holistic(opp_sponsor, candidate_is_us_authorized=False)
    assert result["is_eligible"] is True
    assert result["score"] > 0

    # 2. Positive pattern: Hard disqualification retains evidence and reason
    opp_secret = {
        "company": "Lockheed",
        "role": "SWE Intern",
        "location": "Dallas, TX (US Citizenship Required, No Sponsorship)",
        "terms": "Summer 2027",
        "description": "C++, Clearance required"
    }
    result_secret = evaluate_opportunity_holistic(opp_secret, candidate_is_us_authorized=False)
    assert result_secret["is_eligible"] is False
    assert result_secret["score"] == 0
    assert "citizenship" in result_secret["disqualification_reason"].lower()
    assert result_secret["disqualification_evidence"] != ""
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_scan_opportunities.py::test_hard_eligibility_negation_handling -v`
Expected: FAIL

- [ ] **Step 3: Implement hard eligibility pre-filtering and realistic scoring in `scan_opportunities.py`**

Implementation details:
1. **Negation-Aware Pre-Filtering Gate**:
   - Check disqualifiers with negation lookbehinds/lookaheads (e.g. ignore `citizenship` if preceded by `not required`, `no `, `open to all`, or followed by `sponsorship available`).
   - If disqualified, set `status = "non-eligible"`, `score = 0`, and preserve `disqualification_reason` + `disqualification_evidence` for user inspection. Never silently drop the opportunity.
2. **Scoring on Realistic Available Data (100 Pts Total)**:
   - Technical Domain Alignment (50 pts): Matches between candidate target domains and role title/keywords.
   - Location & Modality Alignment (30 pts): Home market or Remote matches candidate preferences.
   - Season & Timeline Fit (20 pts): Matches target graduation / internship terms.
   - *Conditional Bonus*: If compensation or full job description is fetched, add up to +15 bonus points and mark `confidence: "high"`. Otherwise mark `confidence: "medium"` (feed-derived).

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_scan_opportunities.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/scan_opportunities.py tests/test_scan_opportunities.py
git commit -m "feat(scout): implement negation-aware hard eligibility gate and realistic scoring on available feed data"
```

---

### Task 9: Adversarial "Drafter-Reviewer" Agent Skill Workflow

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `adversarial-recruiter-reviewer-prompt.md`**

Incorporate Claude's requirement:
- The Drafter generates bullets with `[src: <note_id>]` citations.
- The Reviewer runs `scripts/verify_integrity.py` deterministically to reject ungrounded bullets.
- The Reviewer performs a semantic audit:
  - Scope check: does the note actually justify "distributed", "production", or "microservices"?
  - Tone check: flags generic buzzwords ("synergized", "hard worker", "passionate").
  - Google XYZ structure enforcement.

- [ ] **Step 2: Update `.agents/skills/tailored-cv/SKILL.md`**

Document the 3-step loop:
1. Drafter maps background notes to JD requirements with explicit citations.
2. `python scripts/verify_integrity.py` deterministically confirms citations, numbers, and verb tiers.
3. Reviewer executes qualitative review and prompts revisions before user presentation.

- [ ] **Step 3: Commit changes**

```bash
git add 003-extra/prompts/adversarial-recruiter-reviewer-prompt.md .agents/skills/tailored-cv/SKILL.md
git commit -m "feat(skills): introduce adversarial drafter-reviewer workflow with deterministic verify_integrity check"
```

---

## Phase 4: CI/CD Quality Gates & README Truth in Advertising

### Task 10: CI Workflow, Truthful README Badges & Release Hygiene

**Files:**
- Create: `.github/workflows/ci.yml`
- Modify: `README.md`

- [ ] **Step 1: Create `.github/workflows/ci.yml`**

Run on every push and pull request:
1. `pytest tests/ -v` (executing all 79 baseline tests + new unit tests).
2. `python scripts/check_pii.py --mode tracked` (verifying zero committed secrets or real PII in tracked files).
3. `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo` (verifying auditor on static fixtures).

- [ ] **Step 2: Update README.md with truthful claims**

1. Replace static "ATS 100% Parseable" badge with dynamic CI status and accurate copy: `ATS-Optimized Layout & Section Formatter`.
2. Add disclaimer: "CareerVault designs resumes adhering strictly to ATS formatting best practices (single-column, standard headings, parseable contact metadata). No software can guarantee third-party commercial ATS outcomes."
3. Document the new `--doctor` flag and test suite commands.

- [ ] **Step 3: Commit changes**

```bash
git add .github/workflows/ci.yml README.md
git commit -m "ci: add GitHub Actions workflow and update README with truthful ATS formatting claims"
```

---

## Final Verification & Quality Gate

1. **Pytest Suite**: `pytest tests/ -v` (100% passing across all baseline and new tests).
2. **PII Safety Audit**: `python scripts/check_pii.py --mode tracked` (Pass with 0 secrets detected).
3. **Deterministic Ground-Truth Audit**:
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo` (Must PASS).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_unverified_metric.md --background tests/fixtures/demo_vault/ --allow-demo` (Must FAIL with exit code 1).
4. **Offline Doctor Check**: `python setup_vault.py --doctor` (Pass).
5. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working directory.
