# Ecosystem Integrations & Architectural Evolution Plan (Refined)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate proven open-source solutions (Resume-Matcher taxonomy, JobSpy live scraping, career-ops holistic scoring, ai-job-search reviewer loop, RenderCV Typst layout concepts) while implementing a verifiable ground-truth auditor with per-bullet note citations, PII safety guards, multi-agent CLI portability (`AGENTS.md` / `CLAUDE.md`), safe demo vaulting, and historical pipeline funnel tracking.

**Architecture:** A modular adapter architecture extending CareerVault's Python automation engine and Obsidian Markdown vault. External dependencies (`python-jobspy`, `typst`) are declared in `requirements-optional.txt` to keep core setup lightweight. Core algorithms (skill taxonomy regex with word-boundary disambiguation, hard-gated scoring rubrics, prompt workflows, JSON schema bridges, deterministic ground-truth verification) are implemented natively with full legal attribution under MIT and Apache 2.0 licenses.

**Tech Stack:** Python 3.11+, Typst (optional), regex/NLP taxonomy, python-jobspy (optional), pytest, pypdfium2, Obsidian Markdown.

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Full legal notices & complete license texts (MIT, Apache 2.0)
├── AGENTS.md                                                 # Canonical universal agent instructions (self-contained)
├── CLAUDE.md                                                 # Claude Code entry point importing AGENTS.md
├── GEMINI.md                                                 # Gemini entry point importing AGENTS.md
├── requirements.txt                                          # Core lightweight dependencies
├── requirements-optional.txt                                 # Optional heavy dependencies (typst, python-jobspy)
├── setup_vault.py                                            # Added --doctor (offline/online) and safe --demo mode
├── scripts/
│   ├── check_pii.py                                          # Pre-commit PII detector & gitignore safety guard
│   └── verify_integrity.py                                   # Verifiable Ground-Truth auditor (traces bullets to 001-background/)
├── 001-background/
│   ├── contacts/                                             # Networking contacts CRM linked to outreach
│   │   └── .gitkeep
│   └── scripts/
│       └── import_jsonresume.py                              # JSON Resume -> 001-background/ (marks verified: false)
├── 002-cv/
│   ├── template.typ                                          # Modern single-page Typst resume template
│   └── scripts/
│       ├── compile_cv.py                                     # Extended with Typst compilation + PNG preview
│       └── validate_ats.py                                   # Extended with --job-description taxonomy matcher
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt with verify_integrity
├── 004-work-opportunities/
│   ├── pipeline-analytics.md                                 # Dedicated analytics note (preserves Kanban structure)
│   └── scripts/
│       ├── adapters/
│       │   └── jobspy_adapter.py                             # Live multi-board scraper (Indeed-first, cached)
│       ├── scan_opportunities.py                             # Upgraded with hard eligibility gate + fit scoring
│       ├── prune_opportunities.py                            # Upgraded with GET check, dead-link pruner & 2-strike rule
│       └── pipeline_analytics.py                             # Historical funnel conversion statistics (history tracking)
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI for pytest, verify_integrity & check_pii
└── tests/
    ├── test_validate_ats.py                                  # Tests for taxonomy overlap & skill disambiguation
    ├── test_compile_cv.py                                    # Tests for Typst compiler detection & rendering
    ├── test_setup_vault.py                                   # Tests for vault doctor diagnostics & safe demo mode
    ├── test_verify_integrity.py                              # Tests for bullet-to-note citation, metrics & verb audits
    ├── test_check_pii.py                                     # Tests for PII leakage flags & gitignore rules
    ├── test_jobspy_adapter.py                                # Tests for live scraper normalization & caching
    ├── test_import_jsonresume.py                             # Tests for JSON Resume mapping with verified: false
    └── test_pipeline_analytics.py                            # Tests for historical funnel metrics and stale alerts
```

---

## Phase 1: Core Portability, Verifiable Integrity & Data Safety (Highest Priority)

### Task 1: Legal Attribution & Full Third-Party License Documentation

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md` with complete license texts and notices**

In `THIRD_PARTY_LICENSES.md`:
1. Include the full copyright notices and full text of the **MIT License** for:
   - `speedyapply/JobSpy` (SpeedyApply)
   - `rendercv/rendercv` (RenderCV)
   - `santifer/career-ops` (Santiago Fernández de Valderrama)
   - `MadsLorentzen/ai-job-search` (Mads Lorentzen)
   - `jsonresume/jsonresume`
2. Include the full copyright notice, state modifications made, and include the full text of the **Apache License 2.0** for:
   - `srbhr/Resume-Matcher` (Saurabh Rai)

- [ ] **Step 2: Commit changes**

```bash
git add THIRD_PARTY_LICENSES.md
git commit -m "docs: add comprehensive third-party open-source license texts and notices"
```

---

### Task 2: Multi-Agent CLI Portability (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)

**Files:**
- Modify: `AGENTS.md` (make canonical and self-contained)
- Create: `CLAUDE.md` (entry point for Claude Code referencing `AGENTS.md`)
- Modify: `GEMINI.md` (reference canonical `AGENTS.md`)

- [ ] **Step 1: Make `AGENTS.md` the canonical, self-contained universal rulebook**

In `AGENTS.md`:
Include the complete vault principles, Markdown-first rules, flat YAML requirements, non-numeric tags, zero-hallucination ground truth, and the 11 autonomous skills. Avoid OS-specific commands (use `pytest tests/ -v` and `python` instead of Windows-only `py -3.11`).

- [ ] **Step 2: Create `CLAUDE.md` and update `GEMINI.md`**

In `CLAUDE.md`:
Add Claude Code specific routing:
- Points to `AGENTS.md` as canonical rules.
- Test commands: `pytest tests/ -v`
- Key directories and workflow summary.

In `GEMINI.md`:
Add reference pointing to `AGENTS.md` as the canonical source to prevent documentation drift.

- [ ] **Step 3: Commit changes**

```bash
git add AGENTS.md CLAUDE.md GEMINI.md
git commit -m "fix(agents): establish canonical AGENTS.md with cross-platform CLAUDE.md and GEMINI.md entry points"
```

---

### Task 3: Verifiable Ground-Truth Integrity Auditor (`scripts/verify_integrity.py`)

**Files:**
- Create: `scripts/verify_integrity.py`
- Test: `tests/test_verify_integrity.py`

- [ ] **Step 1: Write failing tests in `tests/test_verify_integrity.py`**

Test requirements:
1. Every tailored resume bullet must cite a source note ID or path (e.g., `[src: 001-background/projects/cache.md]`).
2. Numbers/metrics in the bullet (e.g. `45%`, `2M`, `$100k`) must exist in that specific cited note.
3. Seniority verbs (e.g., `Architected`, `Led`, `Spearheaded`) cannot be used if the cited note says `Assisted`, `Contributed to`, or `Supported`.
4. Support Markdown, LaTeX, and Typst (`.typ`) files, handling LaTeX escapes (`\%`, `\$`).

```python
def test_verify_bullet_integrity_catches_unsupported_metrics_and_verbs(tmp_path):
    from verify_integrity import audit_resume_against_background
    
    bg_dir = tmp_path / "001-background"
    (bg_dir / "projects").mkdir(parents=True)
    proj_note = bg_dir / "projects" / "cache.md"
    proj_note.write_text(
        "---\nid: proj-cache\ntitle: Cache\n---\n"
        "Contributed to building Redis cache. Reduced query latency by 20% across 500k requests.",
        encoding="utf-8"
    )
    
    # Resume exaggerates verb ("Architected" instead of "Contributed to") and metric ("45%" instead of "20%")
    bad_resume = (
        "- Architected distributed Redis cache, reducing latency by 45% [src: proj-cache]\n"
    )
    report = audit_resume_against_background(bad_resume, background_dir=bg_dir)
    assert report["passed"] is False
    assert len(report["violations"]) == 2  # 1 verb escalation violation, 1 metric discrepancy violation
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `scripts/verify_integrity.py`**

1. Parse resume bullets across Markdown (`- ...`), LaTeX (`\item ...`), and Typst (`- ...`). Strip escapes (`\%`, `\$`).
2. Extract source citation tag: `[src: <note_id_or_path>]` or HTML comment `<!-- src: <note_id> -->`.
3. Check that cited note exists in `001-background/`.
4. Extract all numeric quantities (`\d+(?:\.\d+)?%?`) and check presence in the source note.
5. Extract action verbs and enforce seniority hierarchy:
   - Leadership verbs (`led`, `architected`, `spearheaded`, `designed`) require explicit grounding.
   - Flag escalations where source says `assisted`, `supported`, or `contributed`.
6. Return structured report + exit code (0 = pass, 1 = violations found).

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/verify_integrity.py tests/test_verify_integrity.py
git commit -m "feat(integrity): implement deterministic ground-truth auditor with per-bullet note citations"
```

---

### Task 4: PII Guard & Safe Demo Mode (`setup_vault.py --demo` & `check_pii.py`)

**Files:**
- Create: `scripts/check_pii.py`
- Modify: `setup_vault.py`
- Modify: `.gitignore`
- Test: `tests/test_check_pii.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing tests in `tests/test_check_pii.py` and `tests/test_setup_vault.py`**

```python
def test_demo_mode_refuses_to_overwrite_existing_vault(tmp_path):
    from setup_vault import setup_demo_vault
    bg_dir = tmp_path / "001-background"
    (bg_dir / "projects").mkdir(parents=True)
    (bg_dir / "projects" / "my_real_work.md").write_text("Secret real project", encoding="utf-8")
    
    # Must refuse to overwrite non-empty vault
    result = setup_demo_vault(vault_root=tmp_path)
    assert result["success"] is False
    assert "already contains data" in result["message"]

def test_demo_notes_are_explicitly_tagged_demo(tmp_path):
    from setup_vault import setup_demo_vault
    result = setup_demo_vault(vault_root=tmp_path, force=True)
    assert result["success"] is True
    sample_file = tmp_path / "001-background" / "projects" / "demo-distributed-cache.md"
    content = sample_file.read_text(encoding="utf-8")
    assert "demo: true" in content
```

- [ ] **Step 2: Run tests to verify failure**

Run: `pytest tests/test_check_pii.py tests/test_setup_vault.py::test_demo_mode_refuses_to_overwrite_existing_vault -v`
Expected: FAIL

- [ ] **Step 3: Implement `scripts/check_pii.py`, `.gitignore` protection, and safe `--demo`**

1. In `.gitignore`:
   - Add explicit pattern for sensitive candidate files: `001-background/credentials.*`, `001-background/private/`.
2. In `scripts/check_pii.py`:
   - Scans staged git files for high-risk secrets (API tokens, private keys, SSN, passport, personal street address).
   - Verifies that files in `001-background/` are not inadvertently committing private contact info unless `--allow-pii` is specified.
3. In `setup_vault.py`:
   - Implement `setup_demo_vault()`:
     - Checks if `001-background/experiences/` or `projects/` already have user content. If yes, aborts with warning unless `--force` is used.
     - Writes sample notes with `demo: true` and `[DEMO]` in frontmatter and titles.

- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/test_check_pii.py tests/test_setup_vault.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/check_pii.py setup_vault.py .gitignore tests/test_check_pii.py tests/test_setup_vault.py
git commit -m "feat(security): add PII guard check and safe non-destructive demo vault mode"
```

---

### Task 5: Technical Skill Taxonomy & Keyword Overlap Matcher (Inspired by Resume-Matcher)

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing tests in `tests/test_validate_ats.py` with token disambiguation**

```python
def test_taxonomy_word_boundary_and_disambiguation():
    from validate_ats import extract_technical_keywords
    # Ambiguous tokens: "Go" (language vs verb), "R" (language vs letter), "C" (language vs letter)
    text_with_languages = "We require Go, R, Python, and PostgreSQL experience."
    keywords = extract_technical_keywords(text_with_languages)
    assert "go" in keywords
    assert "r" in keywords
    assert "python" in keywords
    assert "postgresql" in keywords

    # The verb "go" should NOT match language Go in lowercase prose
    prose = "Candidates should go to the office and r-package something."
    keywords_prose = extract_technical_keywords(prose)
    assert "go" not in keywords_prose

def test_alias_normalization():
    from validate_ats import extract_technical_keywords
    # Postgres and PostgreSQL should normalize to postgresql
    text = "Experience with Postgres, K8s, and ReactJS."
    keywords = extract_technical_keywords(text)
    assert "postgresql" in keywords
    assert "kubernetes" in keywords
    assert "react" in keywords
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_validate_ats.py::test_taxonomy_word_boundary_and_disambiguation -v`
Expected: FAIL

- [ ] **Step 3: Implement taxonomy extraction with regex word boundaries and aliases**

In `002-cv/scripts/validate_ats.py`:
1. Define curated technical taxonomy dictionary with aliases:
   - `{"postgresql": ["postgresql", "postgres"], "kubernetes": ["kubernetes", "k8s"], "react": ["react", "reactjs", "react.js"], ...}`
2. Handle short ambiguous languages:
   - `Go`: Match only uppercase `\bGo\b` or `\bGolang\b`.
   - `R`: Match only `\bR\s*(?:language|programming)?\b` with word boundary or preceded/followed by commas in skills context.
   - `C`: Match only `\bC\s*(?:programming|language)?\b` or `\bC/C\+\+\b`.
3. Add `compare_resume_to_jd(resume_text: str, jd_text: str)` calculating exact keyword overlap %, matched skills, and missing skills.
4. Add `--job-description` flag to `validate_ats.py`.

- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/test_validate_ats.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): implement technical taxonomy keyword overlap matcher with token disambiguation"
```

---

## Phase 2: Pipeline CRM, Funnel Analytics & Vault Diagnostics

### Task 6: Application Pipeline History Tracking, CRM & Dedicated `pipeline-analytics.md`

**Files:**
- Create: `004-work-opportunities/scripts/pipeline_analytics.py`
- Create: `004-work-opportunities/pipeline-analytics.md` (separate from Kanban)
- Modify: `.agents/skills/application-tracker/scripts/manage_pipeline.py`
- Test: `tests/test_pipeline_analytics.py`

- [ ] **Step 1: Write failing tests in `tests/test_pipeline_analytics.py`**

```python
def test_funnel_metrics_with_status_history():
    from pipeline_analytics import calculate_funnel_metrics
    from datetime import date
    
    # An opportunity currently 'rejected' that previously passed 'applied' and 'interview'
    mock_db = {
        "opp-1": {
            "company": "Stripe",
            "role": "SWE",
            "status": "rejected",
            "history": [
                {"status": "applied", "date": "2026-09-01"},
                {"status": "interview", "date": "2026-09-15"},
                {"status": "rejected", "date": "2026-09-28"}
            ]
        },
        "opp-2": {
            "company": "Google",
            "role": "DS",
            "status": "offer",
            "history": [
                {"status": "applied", "date": "2026-09-05"},
                {"status": "interview", "date": "2026-09-20"},
                {"status": "offer", "date": "2026-10-01"}
            ]
        }
    }
    
    metrics = calculate_funnel_metrics(mock_db, reference_date=date(2026, 10, 3))
    # Applied reached: 2, Interview reached: 2, Offer reached: 1
    assert metrics["stage_counts"]["applied"] == 2
    assert metrics["stage_counts"]["interview"] == 2
    assert metrics["stage_counts"]["offer"] == 1
    assert metrics["rates"]["applied_to_interview_percent"] == 100.0
    assert metrics["rates"]["interview_to_offer_percent"] == 50.0
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: FAIL

- [ ] **Step 3: Implement status history tracking and separate analytics note**

1. In `manage_pipeline.py`:
   - When status changes, append `{"status": new_status, "date": today_iso}` to `history` array in `opportunities.json`.
2. In `pipeline_analytics.py`:
   - Calculate stage transition rates based on `history` traversal rather than current status snapshot.
   - Display both **absolute counts** and **percentages**: e.g., `Interview -> Offer: 1 / 2 (50.0%)`.
   - Identify stale applications (in `applied` or `oa_received` for > 14 days without history movement).
   - Write analytics, stale alerts, and Mermaid diagram to dedicated `004-work-opportunities/pipeline-analytics.md` to avoid corrupting `application-pipeline.md` Kanban syntax.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/pipeline_analytics.py 004-work-opportunities/pipeline-analytics.md tests/test_pipeline_analytics.py
git commit -m "feat(pipeline): add historical stage tracking, stale alerts, and dedicated pipeline-analytics.md"
```

---

### Task 7: Vault Diagnostics Suite (`--doctor`) with Offline/Online Modes

**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing tests in `tests/test_setup_vault.py`**

```python
def test_run_doctor_offline_does_not_call_network():
    from setup_vault import run_doctor_diagnostics
    # Running with check_network=False must be fast and 100% deterministic (no HTTP pings)
    report = run_doctor_diagnostics(check_network=False)
    assert "python" in report
    assert "dependencies" in report
    assert "compilers" in report
    assert report["network_checked"] is False
    assert report["required_passed"] is True
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_setup_vault.py::test_run_doctor_offline_does_not_call_network -v`
Expected: FAIL

- [ ] **Step 3: Implement `run_doctor_diagnostics` in `setup_vault.py`**

1. Distinguish between **Required Checks** and **Optional Checks**:
   - Required: Python $\ge$ 3.11, core packages (`pypdfium2`, `pdfplumber`, `fastapi`, `uvicorn`, `pytest`).
   - Optional: At least one LaTeX compiler OR Typst installed, Obsidian CLI in PATH.
2. Add `check_network=False` default for tests, enabled via `--check-network` on CLI.
3. Emit structured diagnostic summary table.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_setup_vault.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(setup): implement vault doctor with offline-safe test modes"
```

---

## Phase 3: Autonomous Intelligence, Fit Scoring & Discovery

### Task 8: On-Demand Multi-Board Live Scraping Adapter via JobSpy (Indeed-First)

**Files:**
- Create: `004-work-opportunities/scripts/adapters/jobspy_adapter.py`
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Create: `requirements-optional.txt`
- Test: `tests/test_jobspy_adapter.py`

- [ ] **Step 1: Write failing tests in `tests/test_jobspy_adapter.py` with caching and normalization**

```python
def test_jobspy_defaults_to_indeed_and_respects_cache(tmp_path):
    from adapters.jobspy_adapter import fetch_live_jobs
    
    # Should default to indeed and cache queries locally
    cache_file = tmp_path / "job_cache.json"
    jobs = fetch_live_jobs("Data Scientist", "Remote", cache_path=cache_file, mock_data=[
        {"title": "Data Scientist", "company": "Acme", "job_url": "https://indeed.com/viewjob?jk=123", "location": "Remote"}
    ])
    assert len(jobs) == 1
    assert cache_file.exists()
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_jobspy_adapter.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `jobspy_adapter.py`**

1. Create `requirements-optional.txt` containing `python-jobspy>=1.1.0`.
2. In `jobspy_adapter.py`:
   - Default scraping source: `["indeed"]` (highest reliability, lowest bot blocking).
   - Make LinkedIn opt-in via `--include-linkedin` flag.
   - Implement local 24-hour file-based cache to avoid repeated requests.
   - Graceful fallback: if scraping is rate-limited, emit clean warning instead of crashing.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_jobspy_adapter.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/adapters/jobspy_adapter.py requirements-optional.txt tests/test_jobspy_adapter.py
git commit -m "feat(scout): add Indeed-first JobSpy live scraping adapter with local caching"
```

---

### Task 9: Adversarial "Drafter-Reviewer" Agent Skill with Deterministic Integrity Audit

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `adversarial-recruiter-reviewer-prompt.md`**

Incorporate Claude's requirement:
- The Drafter generates bullets with `[src: <note_id>]` citations.
- The Reviewer runs `scripts/verify_integrity.py` deterministically to reject ungrounded bullets.
- The Reviewer attacks formatting, length, buzzwords, and Google XYZ compliance.

- [ ] **Step 2: Update `.agents/skills/tailored-cv/SKILL.md`**

Add instructions for running the 3-step loop:
1. Drafter generates cited draft.
2. Script `verify_integrity.py` validates citations and numbers against `001-background/`.
3. Reviewer prompts corrections if integrity check fails or tone is weak.

- [ ] **Step 3: Commit changes**

```bash
git add 003-extra/prompts/adversarial-recruiter-reviewer-prompt.md .agents/skills/tailored-cv/SKILL.md
git commit -m "feat(skills): introduce adversarial drafter-reviewer loop with deterministic integrity auditor"
```

---

### Task 10: Hard-Gated Opportunity Evaluation & Scoring Rubric

**Files:**
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py`**

```python
def test_hard_eligibility_gate_disqualifies_before_scoring():
    from scan_opportunities import evaluate_opportunity_holistic
    
    # An opportunity with a visa requirement that candidate cannot fulfill
    opp = {
        "company": "Defense Tech Corp",
        "role": "SWE Intern",
        "location": "USA (US Citizenship Required)",
        "terms": "Summer 2027",
        "description": "Python, C++, Top Secret Clearance required"
    }
    result = evaluate_opportunity_holistic(opp, candidate_is_us_authorized=False)
    # Must be disqualified immediately with 0 score, NOT score 80+
    assert result["is_eligible"] is False
    assert result["score"] == 0
    assert "citizenship" in result["disqualification_reason"].lower()
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_scan_opportunities.py::test_hard_eligibility_gate_disqualifies_before_scoring -v`
Expected: FAIL

- [ ] **Step 3: Implement hard eligibility pre-filtering and holistic fit scoring**

In `scan_opportunities.py`:
1. **Gate 1: Hard Eligibility Filter**:
   - Work authorization & visa sponsorship (immediate disqualification if ineligible).
   - Graduation term mismatch (immediate disqualification).
   - Disallowed industries (crypto, gambling, etc.).
2. **Gate 2: Holistic Fit Scoring (0–100) on Eligible Jobs**:
   - Technical domain alignment (35 pts).
   - Location & modality match (Remote/Hybrid/Onsite) (25 pts).
   - Compensation vs floor (20 pts).
   - Company tier & growth potential (20 pts).
3. If description is empty from a feed, mark `confidence: "low"` and recommend fetching JD.

- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/test_scan_opportunities.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/scan_opportunities.py tests/test_scan_opportunities.py
git commit -m "feat(scout): implement hard eligibility pre-filtering and holistic fit scoring"
```

---

## Phase 4: CI/CD Quality Gates, Typst Engine & Ecosystem Bridges

### Task 11: CI-Driven Badges, GitHub Actions & README Polish

**Files:**
- Create: `.github/workflows/ci.yml`
- Modify: `README.md`

- [ ] **Step 1: Create `.github/workflows/ci.yml`**

Configure GitHub Actions to run on push/PR:
- Step 1: Install Python 3.11 and dependencies.
- Step 2: Run `pytest tests/ -v`.
- Step 3: Run `python scripts/check_pii.py`.
- Step 4: Run `python scripts/verify_integrity.py --demo`.

- [ ] **Step 2: Update README.md claims and badges**

- Replace static "ATS 100% Parseable" badge with dynamic CI status and realistic copy: `ATS-Optimized & Validated`.
- Update README with Quickstart, `--demo` mode, and `--doctor` troubleshooting.

- [ ] **Step 3: Commit changes**

```bash
git add .github/workflows/ci.yml README.md
git commit -m "ci: add GitHub Actions workflow and update README with realistic ATS badges"
```

---

### Task 12: Lightning Typst Typesetting Engine & Template (Optional/Deferred)

**Files:**
- Create: `002-cv/template.typ`
- Modify: `002-cv/scripts/compile_cv.py`
- Modify: `002-cv/scripts/generate_resume_tex.py` (add Typst data generator)
- Test: `tests/test_compile_cv.py`

- [ ] **Step 1: Create `002-cv/template.typ` and Typst rendering in `compile_cv.py`**
- [ ] **Step 2: Add tests in `tests/test_compile_cv.py`**
- [ ] **Step 3: Verify pass and commit**

```bash
git add 002-cv/template.typ 002-cv/scripts/compile_cv.py tests/test_compile_cv.py
git commit -m "feat(cv): add optional Typst typesetting engine alongside LaTeX"
```

---

## Final Verification & Quality Gate

1. **Test Suite**: `pytest tests/ -v` (100% passing across all old and new tests).
2. **Ground-Truth Integrity**: `python scripts/verify_integrity.py --demo` (Pass).
3. **PII Safety**: `python scripts/check_pii.py` (Pass).
4. **Offline Doctor**: `python setup_vault.py --doctor` (Pass).
5. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working directory.
