# Ecosystem Integrations & Architectural Evolution Plan (Definitive Specification)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement a verifiable ground-truth mechanical gate parsing both Markdown and LaTeX artifacts, a shared technical taxonomy with punctuation lookaheads, a non-fabricating historical pipeline analytics engine, negation-aware eligibility gating, and tracked/staged PII safety guards, while establishing canonical multi-agent CLI portability.

**Architecture:** A modular Python engine and Obsidian Markdown vault. Core components:
1. `taxonomy.py`: A shared canonical taxonomy module defining technical entities, aliases, and context-gated lookaheads.
2. `verify_integrity.py`: A deterministic mechanical gate auditing both Markdown (`<!-- src: id -->`) and LaTeX (`% src: id`) bullets for token-normalized metrics, lemmatized verb tiers, and tech-term grounding against `001-background/`.
3. `check_pii.py`: Tracked/staged PII detector with installable git hook.
4. `track_application.py` & `pipeline_analytics.py`: Atomic history-tracking state machine computing reachability without fabricating backfill dates, outputting to a separate `pipeline-analytics.md`.
5. `scan_opportunities.py`: Hard-gated eligibility pre-filter with sponsorship-denial regexes and calibrated 0–100 scoring on available feed metadata.

**Tech Stack:** Python 3.11+, pytest, pypdfium2, Obsidian Markdown, regex/NLP taxonomy.

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Complete upstream license texts & explicit adaptation notices
├── AGENTS.md                                                 # Canonical universal agent instructions (self-contained)
├── CLAUDE.md                                                 # Claude Code entry point importing AGENTS.md
├── GEMINI.md                                                 # Gemini entry point importing AGENTS.md
├── pytest.ini                                                # Explicit pythonpath configuration for test runner
├── requirements.txt                                          # Core lightweight dependencies
├── setup_vault.py                                            # Added offline-safe --doctor diagnostic suite
├── scripts/
│   ├── check_pii.py                                          # PII detector scanning tracked/staged files with hook support
│   ├── install_hooks.py                                      # Installs pre-commit hook into .git/hooks/
│   └── verify_integrity.py                                   # Deterministic auditor for Markdown and LaTeX bullets
├── 002-cv/
│   └── scripts/
│       ├── taxonomy.py                                       # Shared canonical taxonomy, aliases & lookahead patterns
│       └── validate_ats.py                                   # Taxonomy keyword overlap scanner consuming taxonomy.py
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt with verify_integrity
├── 004-work-opportunities/
│   ├── pipeline-analytics.md                                 # Dedicated analytics note (preserves Kanban structure)
│   └── scripts/
│       ├── scan_opportunities.py                             # Upgraded with hard eligibility gate (negation-aware)
│       └── pipeline_analytics.py                             # Historical funnel conversion statistics (history tracking)
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI for pytest, verify_integrity & check_pii
└── tests/
    ├── fixtures/
    │   ├── demo_vault/
    │   │   └── projects/
    │   │       └── cache.md                                  # Base background note fixture (Redis, 45%, 2M requests, Tier 3 verb)
    │   ├── demo_resume_valid.md                              # Valid Markdown resume fixture with citations
    │   ├── demo_resume_valid.tex                             # Valid LaTeX resume fixture with % src: citations
    │   ├── demo_resume_unverified_metric.md                  # Negative fixture: metric discrepancy (85% vs 45%)
    │   ├── demo_resume_verb_escalation.md                    # Negative fixture: verb escalation (Tier 1 vs Tier 3)
    │   └── demo_resume_unrelated_citation.md                 # Negative fixture: citation mentions ungrounded tech (K8s)
    ├── test_taxonomy.py                                      # Unit tests for shared taxonomy, aliases & context gating
    ├── test_validate_ats.py                                  # Tests for keyword overlap consuming taxonomy.py
    ├── test_setup_vault.py                                   # Tests for offline doctor diagnostics
    ├── test_verify_integrity.py                              # Tests for unit normalization, LaTeX escapes, verb tiers
    ├── test_check_pii.py                                     # Tests for tracked/staged PII scans & hook installer
    └── test_pipeline_analytics.py                            # Tests for history reachability, lock safety & stale alerts
```

---

## Phase 0: Grounding, Pytest Configuration & Test Fixtures

### Task 0: Pytest Configuration, Grounding Verification & Static Fixtures

**Files:**
- Create: `pytest.ini`
- Create: `tests/fixtures/demo_vault/projects/cache.md`
- Create: `tests/fixtures/demo_resume_valid.md`
- Create: `tests/fixtures/demo_resume_valid.tex`
- Create: `tests/fixtures/demo_resume_unverified_metric.md`
- Create: `tests/fixtures/demo_resume_verb_escalation.md`
- Create: `tests/fixtures/demo_resume_unrelated_citation.md`

- [ ] **Step 1: Ground existing script paths and create `pytest.ini`**

Verify existing paths:
- `tests/test_validate_ats.py` currently loads `002-cv/scripts`
- `tests/test_scan_opportunities.py` currently loads `004-work-opportunities/scripts`
- `tests/test_application_tracker.py` currently loads `.agents/skills/application-tracker/scripts/track_application.py`

Create `pytest.ini`:
```ini
[pytest]
testpaths = tests
pythonpath =
    .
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
title: In-Memory Caching Layer
demo: true
---
Assisted with benchmarking and maintaining an in-memory caching layer using Redis and Python.
Reduced query latency by 45% across 2,000,000 requests.
```
*Note: The highest verb in this note is "benchmarking" / "maintaining" (Tier 2 - Contributor), with introductory verb "Assisted" (Tier 3 - Support).*

2. Create `tests/fixtures/demo_resume_valid.md`:
```markdown
- Contributed to benchmarking an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

3. Create `tests/fixtures/demo_resume_valid.tex`:
```latex
\begin{itemize}
    \item Contributed to benchmarking an in-memory caching layer using Redis and Python, reducing latency by 45\% across 2M requests. % src: proj-cache
\end{itemize}
```

4. Create `tests/fixtures/demo_resume_unverified_metric.md` (claims 85% instead of 45%):
```markdown
- Contributed to benchmarking an in-memory caching layer using Redis and Python, reducing latency by 85% across 2M requests. <!-- src: proj-cache -->
```

5. Create `tests/fixtures/demo_resume_verb_escalation.md` (claims "Architected" [Tier 1] over Tier 2 note):
```markdown
- Architected an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

6. Create `tests/fixtures/demo_resume_unrelated_citation.md` (claims ungrounded Kubernetes tech):
```markdown
- Deployed multi-region Kubernetes cluster with Redis, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

- [ ] **Step 3: Run existing test suite to verify zero regressions**

Run: `pytest tests/ -v`
Expected: 79 passed

- [ ] **Step 4: Commit changes**

```bash
git add pytest.ini tests/fixtures/
git commit -m "chore(test): configure pytest pythonpath and static positive/negative fixtures"
```

---

## Phase 1: Portability, Shared Taxonomy & Ground-Truth Verification

### Task 1: Legal Attribution & Verified Upstream Licenses

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md` with complete license texts and explicit modification notices**

Include full license texts, upstream authors, and exact scope:
1. `Resume-Matcher` (Saurabh Rai): Apache 2.0 full text. Explicit note: "Taxonomy dictionaries and technical keyword lists were extracted and adapted into `002-cv/scripts/taxonomy.py`. No vector database or web UI code is copied."
2. `career-ops` (Santiago Fernández de Valderrama, `santifer/career-ops`): MIT License full text. Explicit note: "Holistic evaluation rubrics and diagnostic concepts adapted into `scan_opportunities.py` and `setup_vault.py`."
3. `ai-job-search` (Mads Lorentzen, `MadsLorentzen/ai-job-search`): MIT License full text. Explicit note: "Drafter-Reviewer prompt structure adapted into `.agents/skills/tailored-cv/`."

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

### Task 3: Shared Canonical Technical Taxonomy Module (`002-cv/scripts/taxonomy.py`)

**Files:**
- Create: `002-cv/scripts/taxonomy.py`
- Create: `tests/test_taxonomy.py`

- [ ] **Step 1: Write failing tests in `tests/test_taxonomy.py`**

Test requirements:
1. `test_context_gating_rejects_common_words`: "Go to the office", "R&D", "Vitamin C", and "react to" are NOT matched as technologies.
2. `test_special_character_lookaheads`: Correctly extracts `C++`, `C#`, `Node.js`, `.NET`, `React.js`.
3. `test_alias_normalization`: Normalizes `postgres` $\to$ `postgresql`, `k8s` $\to$ `kubernetes`, `golang` $\to$ `go`.
4. `test_extract_canonical_tech_terms`: Returns normalized set of technical keywords.

```python
def test_taxonomy_context_gating_and_lookaheads():
    from taxonomy import extract_technical_terms
    
    # Negative tests: Common prose must NOT trigger short language matches
    prose = "Candidates should go to the office, work on R&D, take Vitamin C, and react to feedback."
    terms = extract_technical_terms(prose)
    assert "go" not in terms
    assert "r" not in terms
    assert "c" not in terms
    assert "react" not in terms

    # Positive tests: Languages with non-alphanumeric punctuation and technical context
    tech_text = "Requirements: C++, C#, Node.js, React.js, Golang, R programming, PostgreSQL, Python."
    tech_terms = extract_technical_terms(tech_text)
    assert "c++" in tech_terms
    assert "c#" in tech_terms
    assert "node.js" in tech_terms
    assert "react" in tech_terms
    assert "go" in tech_terms
    assert "r" in tech_terms
    assert "postgresql" in tech_terms
    assert "python" in tech_terms
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_taxonomy.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'taxonomy'`

- [ ] **Step 3: Implement `002-cv/scripts/taxonomy.py`**

Implementation details:
1. Define curated technical taxonomy dictionary with canonical names and aliases.
2. Implement regex patterns with lookaheads/lookbehinds:
   - `C++`: `(?<![\w#+])C\+\+(?![\w#+])`
   - `C#`: `(?<![\w#+])C#(?![\w#+])`
   - `Node.js`: `(?<!\w)Node(?:\.js)?(?!\w)`
   - `.NET`: `(?<!\w)\.NET(?!\w)`
3. Implement context-gated disambiguation:
   - `Go`: Match only `\bGolang\b` OR `\bGo\b` when immediately adjacent to technical keywords/slashes (`Go/Python`, `Go developer`, `Go routine`) or inside technical list delimiters (e.g., `Python, Go, Java`). Never match sentence-initial `Go` followed by prepositions.
   - `R`: Match only `\bR\s*(?:language|programming|script|package|studio)\b` or inside technical skills listings. Explicitly ignore `R&D`.
   - `C`: Match only `\bC\s*(?:programming|language)\b` or `\bC/C\+\+\b`. Explicitly ignore single letter "C".
   - `React`: Match `React\.js`, `ReactJS`, or uppercase `\bReact\b` preceded by frontend context. Reject `react to`.
4. Export: `extract_technical_terms(text: str) -> Set[str]`, `normalize_alias(term: str) -> str`.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_taxonomy.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with context-gated lookaheads and alias normalization"
```

---

### Task 4: Deterministic Ground-Truth Integrity Auditor for Markdown & LaTeX (`scripts/verify_integrity.py`)

**Files:**
- Create: `scripts/verify_integrity.py`
- Test: `tests/test_verify_integrity.py`

- [ ] **Step 1: Write failing tests in `tests/test_verify_integrity.py`**

Test requirements:
1. `test_valid_markdown_resume_passes_audit`: Valid Markdown fixture passes with 0 violations.
2. `test_valid_latex_resume_passes_audit`: Valid LaTeX fixture with `% src:` comments and LaTeX escapes (`\%`, `\$`) passes with 0 violations.
3. `test_unverified_metric_fails`: 85% vs 45% flags metric discrepancy.
4. `test_unit_normalization`: `2M` matches `2,000,000`; `45%` matches `45 percent`; `$100k` matches `100,000 USD`.
5. `test_verb_escalation_fails`: "Architected" (Tier 1) flags escalation when source note highest verb is "benchmarking" (Tier 2).
6. `test_unrelated_citation_fails`: If the bullet mentions technologies (e.g. "Kubernetes") that never appear anywhere in the cited note, flag ungrounded claim.
7. `test_demo_citation_rejected_in_production`: When `--allow-demo` is NOT set, any citation to a note with `demo: true` fails the audit.

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'verify_integrity'`

- [ ] **Step 3: Implement `scripts/verify_integrity.py`**

Implementation details:
1. **Bullet & Citation Extraction**:
   - For Markdown: Parse bullets matching `^\s*[-*]\s+(.*?)(?:<!--\s*src:\s*([a-zA-Z0-9_\-./]+)\s*-->|\[src:\s*([a-zA-Z0-9_\-./]+)\])?$`.
   - For LaTeX: Parse items matching `\\item\s+(.*?)(?:%\s*src:\s*([a-zA-Z0-9_\-./]+))?$`. Strip LaTeX macros (`\textbf{...}`, `\textit{...}`) and unescape (`\%` $\to$ `%`, `\$` $\to$ `$`, `\&` $\to$ `&`).
2. **Unit & Number Normalizer**:
   - Extract numbers and canonicalize:
     - `k` $\to \times 10^3$, `M`/`m` $\to \times 10^6$, `B`/`b` $\to \times 10^9$.
     - Percentages (`%` and `percent`).
     - Currency symbols (`$` and `USD`).
   - Match numbers using unit-normalized equality (e.g. `2000000.0 == 2000000.0`).
3. **Verb Lemmatization & Tier Hierarchy**:
   - Tier 1 (Leadership): `architect`, `lead`, `spearhead`, `found`, `direct`, `design`.
   - Tier 2 (Core Contributor): `build`, `develop`, `implement`, `engineer`, `optimize`, `create`, `benchmark`, `maintain`, `reduce`.
   - Tier 3 (Support/Assistance): `assist`, `support`, `contribute`, `help`, `participate`.
   - Extract leading action verb from bullet, lemmatize (`architected` $\to$ `architect`, `contributed` $\to$ `contribute`), and compare against highest verb in cited note.
4. **Technical Term Grounding**:
   - Use `taxonomy.extract_technical_terms()` to extract technical entities from bullet.
   - Every technical entity extracted from the bullet MUST exist in the cited note's extracted technical entities.
5. **CLI Contract**:
   - `python scripts/verify_integrity.py --resume <path> --background <path> [--allow-demo]`
   - Exit code 0 on pass, 1 on violations.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/verify_integrity.py tests/test_verify_integrity.py
git commit -m "feat(integrity): implement deterministic ground-truth mechanical gate for Markdown and LaTeX bullets"
```

---

### Task 5: Technical Taxonomy Keyword Overlap Scanner in `validate_ats.py`

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing tests in `tests/test_validate_ats.py`**

```python
def test_compare_resume_against_job_description_with_taxonomy():
    from validate_ats import compare_resume_to_jd
    resume_text = (
        "Software Engineer with experience in Python, SQL, Docker, and PostgreSQL. "
        "Built predictive models using Scikit-Learn. Reduced query latency by 45% across 2M records."
    )
    jd_text = "Looking for Python, SQL, Docker, Kubernetes, PyTorch, and AWS."
    
    result = compare_resume_to_jd(resume_text, jd_text)
    assert result["overlap_ratio"] > 0
    assert "python" in result["matched_skills"]
    assert "sql" in result["matched_skills"]
    assert "docker" in result["matched_skills"]
    assert "kubernetes" in result["missing_skills"]
    assert "pytorch" in result["missing_skills"]
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_validate_ats.py::test_compare_resume_against_job_description_with_taxonomy -v`
Expected: FAIL

- [ ] **Step 3: Implement `compare_resume_to_jd` in `validate_ats.py` consuming `taxonomy.py`**

1. Import `extract_technical_terms` from `taxonomy.py`.
2. Implement `compare_resume_to_jd(resume_text: str, jd_text: str) -> Dict[str, Any]`:
   - Extracts resume skills and JD skills using `taxonomy.extract_technical_terms`.
   - Computes: `matched_skills = resume_skills & jd_skills`, `missing_skills = jd_skills - resume_skills`.
   - `overlap_ratio = len(matched_skills) / max(len(jd_skills), 1)`.
3. Add `--job-description` flag to `validate_ats.py` CLI parser.
4. Update docstring and CLI help: Label accurately as "ATS Format & Technical Taxonomy Overlap Scanner" (not claiming 100% ATS guarantee).

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_validate_ats.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): integrate shared taxonomy keyword overlap scanner into validate_ats.py"
```

---

## Phase 2: Pipeline CRM, Funnel Analytics & Vault Diagnostics

### Task 6: PII Guard for Tracked & Staged Files (`scripts/check_pii.py` & `install_hooks.py`)

**Files:**
- Create: `scripts/check_pii.py`
- Create: `scripts/install_hooks.py`
- Modify: `.gitignore`
- Test: `tests/test_check_pii.py`

- [ ] **Step 1: Write failing tests in `tests/test_check_pii.py` with runtime-generated test files**

```python
def test_scan_runtime_file_detects_real_secrets(tmp_path):
    from check_pii import scan_text_for_pii
    
    # Real looking AWS key
    secret_text = 'aws_secret = "AKIAIOSFODNN7EXAMPLE"'
    res = scan_text_for_pii(secret_text)
    assert res["has_high_risk_secrets"] is True
    assert "aws_key" in res["detected_types"]

def test_placeholder_allowlist_does_not_mask_real_secrets():
    from check_pii import scan_text_for_pii
    
    # Placeholders pass
    clean_text = "Candidate Name: Alex Rivera\nEmail: alex.candidate@example.com\nPhone: +1 555 0100"
    res_clean = scan_text_for_pii(clean_text)
    assert res_clean["has_high_risk_secrets"] is False
    assert res_clean["has_personal_pii"] is False

    # A real email on the same line must still be caught
    dirty_text = "Contact: user@realcompany.com or alex.candidate@example.com"
    res_dirty = scan_text_for_pii(dirty_text)
    assert res_dirty["has_personal_pii"] is True
    assert "email" in res_dirty["detected_types"]
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_check_pii.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `scripts/check_pii.py`, `install_hooks.py`, and `.gitignore`**

1. In `.gitignore`:
   - Add explicit ignore patterns: `001-background/private/`, `001-background/credentials.*`, `**/*.secret`, `**/*.key`.
2. In `scripts/check_pii.py`:
   - Modes: `--mode staged` (reads `git diff --cached`) and `--mode tracked` (reads `git ls-files` for CI).
   - High-confidence patterns:
     - Private RSA/SSH keys (`BEGIN (?:RSA )?PRIVATE KEY`).
     - API tokens (GitHub `ghp_`, AWS `AKIA`, Slack `xox[baprs]`).
     - Real SSN (`\b(?!000|666|9\d{2})\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b`).
     - Non-placeholder emails: `[A-Za-z0-9._%+-]+@(?!example\.com|domain\.com)[A-Za-z0-9.-]+\.[A-Za-z]{2,}`.
     - Real phone numbers (excluding `+1 555 0100`).
3. In `scripts/install_hooks.py`:
   - Writes pre-commit hook script executing `python scripts/check_pii.py --mode staged` before commit.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_check_pii.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/check_pii.py scripts/install_hooks.py .gitignore tests/test_check_pii.py
git commit -m "feat(security): implement PII detector for tracked/staged files with hook installer"
```

---

### Task 7: Historical Pipeline Stage Tracking, CRM & Dedicated `pipeline-analytics.md`

**Files:**
- Create: `004-work-opportunities/scripts/pipeline_analytics.py`
- Create: `004-work-opportunities/pipeline-analytics.md` (separate from Kanban)
- Modify: `.agents/skills/application-tracker/scripts/track_application.py`
- Test: `tests/test_pipeline_analytics.py`

- [ ] **Step 1: Write failing tests in `tests/test_pipeline_analytics.py`**

Test requirements:
1. `test_legacy_record_without_history_is_excluded_from_conversion_rates`: Unrecorded history is not fabricated with fake dates.
2. `test_funnel_reachability_mapping`: A record with `history: [applied, interview, rejected]` correctly credits `applied` and `interview` reachability, and terminates at `rejected`.
3. `test_minimum_sample_size_warning`: Appends statistical caveat when tracked $N < 10$.
4. `test_file_lock_prevents_corrupted_writes`: File lock context manager prevents race conditions.

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: FAIL

- [ ] **Step 3: Implement atomic history tracking and dedicated analytics note**

1. In `track_application.py`:
   - When updating `pipeline_status`, append `{"status": new_status, "date": date_str}` to `history` list.
   - Use cross-platform file locking (`.lock` lockfile with context manager) around read-modify-write of `opportunities.json`.
2. In `pipeline_analytics.py`:
   - Compute reachability only on records with non-empty `history`.
   - Track reachability:
     - `Applied`: count of all jobs that reached `applied`.
     - `Interview`: count of all jobs that reached `interview` or `offer`.
     - `Offer`: count of all jobs that reached `offer`.
   - Display absolute numbers alongside rates: `Interview -> Offer: 2 / 5 (40.0%)`.
   - If total applications $< 10$, append: `> [!NOTE] Sample size (N < 10) is too small for statistical significance.`
   - Detect stale applications: `pipeline_status == "applied"` for $> 14$ days without history movement.
   - Output to dedicated note: `004-work-opportunities/pipeline-analytics.md` (does NOT touch `application-pipeline.md`).

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/pipeline_analytics.py 004-work-opportunities/pipeline-analytics.md .agents/skills/application-tracker/scripts/track_application.py tests/test_pipeline_analytics.py
git commit -m "feat(pipeline): implement atomic history tracking, reachability analytics, and dedicated pipeline-analytics.md"
```

---

### Task 8: Vault Diagnostics Suite (`--doctor`) with Offline-Safe Test Mode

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

### Task 9: Hard-Gated Opportunity Evaluation with Negation & Calibrated Scoring

**Files:**
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py`**

Test requirements:
1. `test_hard_eligibility_negation_handling`: "Citizenship not required" does NOT disqualify.
2. `test_sponsorship_denial_phrases_disqualify`: "does not offer sponsorship" or "unable to sponsor" sets `status = "non-eligible"`, `score = 0`, and preserves reason and evidence.
3. `test_empty_description_fail_safe_evaluation`: When description is empty, evaluate based on Title, Company, and Location with `scope: "metadata_only"` and `confidence: "medium"`.
4. `test_score_strictly_bounded_100`: Score is strictly within [0, 100].

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_scan_opportunities.py::test_hard_eligibility_negation_handling -v`
Expected: FAIL

- [ ] **Step 3: Implement hard eligibility pre-filtering and calibrated scoring in `scan_opportunities.py`**

Implementation details:
1. Candidate profile config source: Load dynamically via `candidate_profile.load_profile()`.
2. Sponsorship denial regexes:
   - `r'\b(?:no|not?|does not|cannot|unable to|will not)\s+(?:offer|provide|support|sponsor)\s+(?:visa|sponsorship|work authorization)\b'`
   - `r'\b(?:us citizenship required|must be a us citizen|clearance required)\b'`
3. Negation handling: Ignore `citizenship` when preceded by `no ` or `not ` or followed by `not required` (`\bcitizenship\s+not\s+required\b`).
4. Preserved evidence: Disqualified listings are stored with `status = "non-eligible"`, `score = 0`, `disqualification_reason`, and `disqualification_evidence`.
5. Scoring strictly on [0, 100]:
   - Technical Domain Alignment (50 pts)
   - Location & Modality Alignment (30 pts)
   - Season & Timeline Fit (20 pts)
   - Total score bounded strictly to $\le 100$.
   - Output orthogonal field `confidence`: `"high"` if full JD was fetched, `"medium"` if feed metadata only.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_scan_opportunities.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/scan_opportunities.py tests/test_scan_opportunities.py
git commit -m "feat(scout): implement negation-aware hard eligibility gates and calibrated 0-100 scoring"
```

---

### Task 10: Adversarial "Drafter-Reviewer" Agent Skill Workflow

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `adversarial-recruiter-reviewer-prompt.md`**

Incorporate Claude's requirement:
- The Drafter generates bullets with `<!-- src: <note_id> -->` (Markdown) or `% src: <note_id>` (LaTeX).
- The Reviewer runs `python scripts/verify_integrity.py` deterministically to reject ungrounded bullets.
- The Reviewer performs a qualitative audit:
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

### Task 11: CI Workflow, Truthful README Badges & Release Hygiene

**Files:**
- Create: `.github/workflows/ci.yml`
- Modify: `README.md`

- [ ] **Step 1: Create `.github/workflows/ci.yml`**

Run on every push and pull request:
1. Checkout repository.
2. Set up Python 3.11 with pip caching.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run test suite: `pytest tests/ -v`.
5. Run PII scan on tracked files: `python scripts/check_pii.py --mode tracked`.
6. Run ground-truth auditor on static fixtures:
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo` (Must PASS).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo` (Must PASS).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_unverified_metric.md --background tests/fixtures/demo_vault/ --allow-demo` (Must FAIL with exit code 1).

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
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo` (Must PASS).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_unverified_metric.md --background tests/fixtures/demo_vault/ --allow-demo` (Must FAIL with exit code 1).
4. **Offline Doctor Check**: `python setup_vault.py --doctor` (Pass).
5. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working directory.
