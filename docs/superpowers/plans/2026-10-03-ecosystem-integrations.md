# Ecosystem Integrations & Architectural Evolution Plan (Definitive Specification - Rev 4)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement a verifiable ground-truth mechanical gate parsing both Markdown and LaTeX artifacts, a shared technical taxonomy with punctuation lookaheads, a non-fabricating historical pipeline analytics engine, negation-aware candidate-conditioned eligibility gating, and tracked/staged PII safety guards, while establishing canonical multi-agent CLI portability and atomic data integrity.

**Architecture:** A modular Python engine and Obsidian Markdown vault. Core components:
1. `taxonomy.py`: A shared canonical taxonomy module defining technical entities, aliases, context-gated lookaheads, and prominent Apache 2.0 attribution notices.
2. `verify_integrity.py`: A deterministic mechanical gate auditing both Markdown (`<!-- src: id -->`) and LaTeX (`% src: id`) bullets for token-normalized metrics, claim-level verb grounding (candidate role vs. subordinate/outcome verbs), untiered verb flagging, path-confined ID resolution, demo-data protection, and tech-term grounding against `001-background/`.
3. `check_pii.py`: Tracked/staged PII detector with runtime-safe tests, added-lines-only diff scanning, RFC allowlisting, `.piiignore` baseline support, and an installable pre-commit hook.
4. `track_application.py` & `pipeline_analytics.py`: Atomic history-tracking state machine (`LockedAtomicWriter` with tempfile + `os.replace` and stale-lock recovery) computing symmetric funnel reachability across linear and terminal statuses without fabricating dates, outputting to a dedicated `pipeline-analytics.md`.
5. `scan_opportunities.py` & `candidate_profile.py`: Candidate-conditioned hard eligibility pre-filtering evaluating sponsorship need, citizenship, and clearance against comprehensive regex patterns with negation scoping, coupled with calibrated 0–100 scoring.

**Tech Stack:** Python 3.11+, pytest, pypdfium2, pdfplumber, Obsidian Markdown, deterministic regex/NLP parsing.

---

## Audit Scope & Grounding Boundaries

CareerVault establishes deterministic, verifiable mechanical gates to prevent candidate exaggeration and factual drift. To maintain truth in advertising, its boundaries are explicitly defined:
1. **Audited Surface Area**: Gated strictly on factual bullet items in work experience, projects, and technical activities within candidate resume drafts (`002-cv/Custom/*.md` and `002-cv/Custom/*.tex`). Standalone summary paragraphs and skills lists are audited for taxonomy validity by `validate_ats.py`, but metric/verb ground-truth gating is strictly enforced on all cited bullets.
2. **Deterministic Token-Normalized Grounding**: CareerVault verifies that numbers, metrics, technologies, and action verb tiers in resume bullets are grounded in cited source notes in `001-background/`. Number matching validates unit-normalized numerical equivalence (e.g., $2\text{M} = 2,000,000$, $45\% = 45\text{ percent}$); it is not an end-to-end semantic quantity-binding prover.
3. **No "Zero-Hallucination" False Claims**: CareerVault rejects marketing hyperbole. The mechanical gate guarantees *deterministic mechanical verification of cited claims against background records*, not theoretical zero-hallucination across ungrounded generative prose.

---

## Non-Goals & Deferred Integrations

To maintain execution rigor and avoid architectural bloat, the following upstream concepts are explicitly marked as non-goals for this milestone:
1. **Live Headless Browser Scraping**: Deferred. Opportunity discovery relies strictly on curated, structured markdown feeds and tables from the 19 tracked repositories in `sources.json`.
2. **Typst / RenderCV Compilation Engines**: Deferred. CareerVault maintains a Markdown-first authoring workflow with LaTeX (`.tex`) as the canonical final compilation target for precision ATS formatting.
3. **JSON Resume Bidirectional Import/Export**: Deferred pending upstream schema consensus on citation and metadata preservation.
4. **Ephemeral Demo Vault Mode**: Replaced with hermetic, isolated test fixtures in `tests/fixtures/demo_vault/` and explicit `--allow-demo` CLI gating.

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Upstream license texts (Apache 2.0, MIT) & explicit adaptation notices
├── .piiignore                                                 # Optional allowlist/baseline for false-positive emails/phones
├── AGENTS.md                                                 # Canonical universal agent instructions (self-contained)
├── CLAUDE.md                                                 # Claude Code entry point importing AGENTS.md
├── GEMINI.md                                                 # Gemini entry point importing AGENTS.md
├── pytest.ini                                                # Explicit verified pythonpath configuration for test runner
├── requirements.txt                                          # Core lightweight dependencies
├── setup_vault.py                                            # Added offline-safe --doctor diagnostic suite
├── scripts/
│   ├── check_pii.py                                          # PII detector scanning tracked/staged (+ lines only) with hook support
│   ├── install_hooks.py                                      # Installs pre-commit hook into .git/hooks/
│   └── verify_integrity.py                                   # Deterministic auditor for Markdown and LaTeX bullets (with sys.path bootstrap)
├── 001-background/
│   ├── candidate_profile.py                                  # Dynamic profile loader parsing preferences.json with granular schema
│   ├── preferences.example.json                              # Committed schema template with citizenship, sponsorship & clearance fields
│   └── preferences.json                                      # Candidate configuration (gitignored for privacy)
├── 002-cv/
│   └── scripts/
│       ├── compile_cv.py                                     # CV compiler updated to gate PDF generation on verify_integrity
│       ├── taxonomy.py                                       # Shared canonical taxonomy, aliases & lookahead patterns (Apache §4b notice)
│       └── validate_ats.py                                   # Taxonomy keyword overlap scanner consuming taxonomy.py
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt with verify_integrity
├── 004-work-opportunities/
│   ├── pipeline-analytics.md                                 # Dedicated analytics note (preserves Kanban structure)
│   └── scripts/
│       ├── scan_opportunities.py                             # Upgraded with candidate-conditioned hard eligibility gate
│       └── pipeline_analytics.py                             # Historical funnel conversion statistics with LockedAtomicWriter
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI for pytest, verify_integrity & check_pii
└── tests/
    ├── fixtures/
    │   ├── demo_vault/
    │   │   └── projects/
    │   │       └── cache.md                                  # Base background note fixture (Redis, 45%, 2M requests, Role: Assisted)
    │   ├── demo_resume_valid.md                              # Valid Markdown resume fixture with citations (Role: Assisted/Contributed)
    │   ├── demo_resume_valid.tex                             # Valid LaTeX resume fixture with % src: citations (Multi-line & macros)
    │   ├── demo_resume_unverified_metric.md                  # Negative fixture: metric discrepancy (85% vs 45%)
    │   ├── demo_resume_verb_escalation.md                    # Negative fixture: verb escalation (Tier 2 "Built" over Tier 3 "Assisted")
    │   ├── demo_resume_verb_escalation_tier1.md              # Negative fixture: verb escalation (Tier 1 "Architected" over Tier 3 "Assisted")
    │   ├── demo_resume_uncited_bullet.md                     # Negative fixture: bullet missing background citation
    │   └── demo_resume_unrelated_citation.md                 # Negative fixture: citation mentions ungrounded tech (K8s)
    ├── test_taxonomy.py                                      # Unit tests for shared taxonomy, aliases, edge cases & lookaheads
    ├── test_validate_ats.py                                  # Tests for keyword overlap consuming taxonomy.py
    ├── test_setup_vault.py                                   # Tests for offline doctor diagnostics
    ├── test_verify_integrity.py                              # Tests for unit normalization, LaTeX escapes, verb tiers & path confinement
    ├── test_check_pii.py                                     # Tests for tracked/staged PII scans with runtime token construction
    └── test_pipeline_analytics.py                            # Tests for history reachability, atomic write locks & stale alerts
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
- Create: `tests/fixtures/demo_resume_verb_escalation_tier1.md`
- Create: `tests/fixtures/demo_resume_uncited_bullet.md`
- Create: `tests/fixtures/demo_resume_unrelated_citation.md`

- [ ] **Step 1: Verify existing test configuration and create `pytest.ini`**

Check root directory for existing configuration files (`pyproject.toml`, `setup.cfg`, `tox.ini`). Verify that no conflicting `pythonpath` or test settings exist.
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
*Candidate Role Specification*: The candidate's primary action verb for this project is "Assisted" (Tier 3 - Support). Gerund activities ("benchmarking", "maintaining") and the team outcome verb ("Reduced") describe what was worked on, but do NOT elevate the candidate's personal contribution tier to Core Implementer (Tier 2) or Architect (Tier 1).

2. Create `tests/fixtures/demo_resume_valid.md`:
```markdown
- Assisted with benchmarking an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

3. Create `tests/fixtures/demo_resume_valid.tex`:
```latex
\begin{itemize}
    \item Assisted with benchmarking an in-memory caching layer using Redis and Python,
          reducing latency by 45\% across 2M requests. % src: proj-cache
\end{itemize}
```

4. Create `tests/fixtures/demo_resume_unverified_metric.md` (claims 85% instead of 45%):
```markdown
- Assisted with benchmarking an in-memory caching layer using Redis and Python, reducing latency by 85% across 2M requests. <!-- src: proj-cache -->
```

5. Create `tests/fixtures/demo_resume_verb_escalation.md` (claims "Built" [Tier 2] over Tier 3 role "Assisted"):
```markdown
- Built an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

6. Create `tests/fixtures/demo_resume_verb_escalation_tier1.md` (claims "Architected" [Tier 1] over Tier 3 role "Assisted"):
```markdown
- Architected an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

7. Create `tests/fixtures/demo_resume_uncited_bullet.md` (missing citation):
```markdown
- Assisted with benchmarking an in-memory caching layer using Redis and Python, reducing latency by 45% across 2M requests.
```

8. Create `tests/fixtures/demo_resume_unrelated_citation.md` (claims ungrounded Kubernetes tech):
```markdown
- Deployed multi-region Kubernetes cluster with Redis, reducing latency by 45% across 2M requests. <!-- src: proj-cache -->
```

- [ ] **Step 3: Run existing test suite to verify zero regressions**

Run: `pytest tests/ -v` (or `py -3.11 -m pytest tests/ -v` on Windows).
Expected: 79 passed.

- [ ] **Step 4: Commit changes**

```bash
git add pytest.ini tests/fixtures/
git commit -m "chore(test): configure verified pytest pythonpath and static positive/negative fixtures"
```

---

## Phase 1: Portability, Shared Taxonomy & Ground-Truth Verification

### Task 1: Legal Attribution, License Text Retrieval & In-File Apache Notices

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Retrieve verbatim upstream licenses and write `THIRD_PARTY_LICENSES.md`**

Fetch and record full license texts, upstream copyright holders, repository URLs, and explicit adaptation boundaries:
1. `Resume-Matcher` (Copyright 2024 Saurabh Rai): Full Apache 2.0 text.
   - Adaptation Notice: "Taxonomy dictionaries and technical keyword lists were extracted and adapted into `002-cv/scripts/taxonomy.py`. No vector database, parsing backend, or web UI code is copied."
   - Upstream Notice check: Confirm upstream repository contains no separate `NOTICE` file requiring reproduction.
2. `career-ops` (Copyright 2024 Santiago Fernández de Valderrama, `santifer/career-ops`): Full MIT License text.
   - Adaptation Notice: "Evaluation criteria, doctor diagnostics, and portfolio structure concepts adapted into `setup_vault.py` and `scan_opportunities.py`."
3. `ai-job-search` (Copyright 2024 Mads Lorentzen, `MadsLorentzen/ai-job-search`): Full MIT License text.
   - Adaptation Notice: "Adversarial drafter-reviewer prompting patterns adapted into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`."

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
- Deterministic ground-truth gating rules.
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
1. `test_context_gating_rejects_common_words`: "Go to the office", "sentence-initial Go to market", "Go-to-market strategy", "R&D", "Vitamin C", and "react to feedback" are NOT matched as technologies.
2. `test_bare_node_vs_nodejs`: Matches `Node.js` and `NodeJS`, but rejects bare "Node" when used as "cluster node", "worker node", or "graph node".
3. `test_special_character_lookaheads`: Correctly extracts `C++`, `C#`, `Node.js`, `.NET`, `React.js`.
4. `test_delimited_and_slash_adjacent_languages`: Matches `Go/Python`, `Python, Go, Java`, `R programming`, `R language`, `C/C++`.
5. `test_alias_normalization`: Normalizes `postgres` $\to$ `postgresql`, `k8s` $\to$ `kubernetes`, `golang` $\to$ `go`.

```python
def test_taxonomy_comprehensive_context_gating():
    from taxonomy import extract_technical_terms
    
    # Negative tests: Common prose and compound words must NOT trigger short language matches
    prose = (
        "Candidates should go to the office and execute a go-to-market strategy. "
        "Work on R&D initiatives, take Vitamin C daily, react to team feedback, "
        "and configure each worker node in the compute graph."
    )
    terms = extract_technical_terms(prose)
    assert "go" not in terms
    assert "r" not in terms
    assert "c" not in terms
    assert "react" not in terms
    assert "node.js" not in terms

    # Positive tests: Languages with non-alphanumeric punctuation and technical context
    tech_text = "Requirements: C++, C#, Node.js, React.js, Golang, R programming, PostgreSQL, Python, Go/Docker."
    tech_terms = extract_technical_terms(tech_text)
    assert "c++" in tech_terms
    assert "c#" in tech_terms
    assert "node.js" in tech_terms
    assert "react" in tech_terms
    assert "go" in tech_terms
    assert "r" in tech_terms
    assert "postgresql" in tech_terms
    assert "python" in tech_terms
    assert "docker" in tech_terms
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_taxonomy.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'taxonomy'`

- [ ] **Step 3: Implement `002-cv/scripts/taxonomy.py` with Apache §4(b) notice**

Implementation details:
1. Prominent in-file Apache 2.0 §4(b) modification notice:
   ```python
   # Copyright 2024 Saurabh Rai (Resume-Matcher).
   # Adapted under the Apache License, Version 2.0 on 2026-10-03 by CareerVault.
   # Prominent Notice: Modified to extract technical terms into a standalone taxonomy with context-gated lookaheads and alias normalization.
   ```
2. Curated Technical Dictionary & Aliases:
   - Languages: Python, JavaScript, TypeScript, Go (Golang), C++, C#, Rust, Java, R, SQL, Scala, Kotlin, Bash.
   - Frameworks & Libs: React, Angular, Vue, Node.js, FastAPI, Flask, Django, PyTorch, TensorFlow, Scikit-Learn, Pandas, NumPy.
   - Data & Cloud: PostgreSQL, MySQL, Redis, MongoDB, Elasticsearch, AWS, GCP, Azure, Docker, Kubernetes, Kafka, Spark.
3. Lookahead/lookbehind patterns:
   - `C++`: `(?<![\w#+])C\+\+(?![\w#+])`
   - `C#`: `(?<![\w#+])C#(?![\w#+])`
   - `Node.js`: `(?<!\w)(?:Node\.js|NodeJS)(?!\w)` (Bare `Node` excluded unless explicitly followed by `.js` or `JS`).
   - `.NET`: `(?<!\w)\.NET(?!\w)`
4. Context-gated disambiguation:
   - `Go`: Match only `\bGolang\b`, slash-adjacent `(?:Go/|/Go)`, or `\bGo\b` when surrounded by programming list delimiters (`,\s*Go\b`, `\bGo\s*,`). Explicitly reject `\bgo-to-market\b`, sentence-initial `^Go\b`, and `\bgo\s+to\b`.
   - `R`: Match only `\bR\s*(?:language|programming|script|package|studio)\b` or slash-adjacent `R/Python`. Explicitly reject `R&D` and single letter `R`.
   - `C`: Match only `\bC\s*(?:programming|language)\b` or `\bC/C\+\+\b`. Explicitly reject single letter `C`.
   - `React`: Match `React\.js`, `ReactJS`, or `\bReact\b` preceded/followed by frontend context. Reject `react to`.
5. Export: `extract_technical_terms(text: str) -> Set[str]`, `normalize_alias(term: str) -> str`.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_taxonomy.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with context-gated lookaheads and Apache license notice"
```

---

### Task 4: Deterministic Ground-Truth Integrity Auditor for Markdown & LaTeX (`scripts/verify_integrity.py`)

**Files:**
- Create: `scripts/verify_integrity.py`
- Modify: `002-cv/scripts/compile_cv.py`
- Create: `tests/test_verify_integrity.py`

- [ ] **Step 1: Write failing tests in `tests/test_verify_integrity.py`**

Test requirements:
1. `test_valid_markdown_resume_passes_audit`: Valid Markdown fixture passes with 0 violations.
2. `test_valid_latex_resume_with_multiline_and_macros_passes`: Valid LaTeX fixture with multi-line `\item`, custom macros (`\resumeItem{...}`), nested braces (`\textbf{...}`), LaTeX escapes (`\%`, `\$`), and continuation line `% src:` comments passes with 0 violations.
3. `test_unverified_metric_fails`: 85% vs 45% flags metric discrepancy.
4. `test_unit_normalization`: `2M` matches `2,000,000`; `45%` matches `45 percent`; `$100k` matches `100,000 USD`.
5. `test_claim_level_verb_escalation_fails`: "Built" (Tier 2) or "Architected" (Tier 1) claimed in resume bullet fails when the cited background sentence states candidate role was "Assisted" (Tier 3), despite presence of subordinate gerunds ("benchmarking", "maintaining") or team outcomes ("Reduced").
6. `test_untiered_verb_flagged_for_review`: Unmapped action verb ("Synthesized") triggers `UNKNOWN_VERB_TIER` violation.
7. `test_uncited_bullet_rejected`: Any resume bullet lacking an explicit citation fails with `UncitedBulletError`.
8. `test_path_confinement_and_duplicate_id_resolution`:
   - Valid ID `proj-cache` resolves to `tests/fixtures/demo_vault/projects/cache.md`.
   - Path traversal attempt `<!-- src: ../../etc/passwd -->` fails with `SecurityViolation`.
   - Duplicate frontmatter `id` in background directory raises `DuplicateBackgroundIdError`.
9. `test_demo_citation_rejected_without_flag`: Citing `demo: true` note without `--allow-demo` fails the audit.
10. `test_cli_standalone_execution`: Executing `python scripts/verify_integrity.py` via `subprocess.run` directly outside pytest succeeds without `ModuleNotFoundError: No module named 'taxonomy'`.

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'verify_integrity'`

- [ ] **Step 3: Implement `scripts/verify_integrity.py`**

Implementation details:
1. **CLI sys.path Bootstrap**:
   ```python
   import sys
   from pathlib import Path
   REPO_ROOT = Path(__file__).resolve().parent.parent
   CV_SCRIPTS_DIR = REPO_ROOT / "002-cv" / "scripts"
   if str(CV_SCRIPTS_DIR) not in sys.path:
       sys.path.insert(0, str(CV_SCRIPTS_DIR))
   from taxonomy import extract_technical_terms
   ```
2. **Robust Multi-line Bullet & Citation Extraction**:
   - For Markdown: Parse bullets beginning with `^\s*[-*]\s+(.*)` and consume continuation lines until next bullet or blank line. Extract citation: `(?:<!--\s*src:\s*([a-zA-Z0-9_\-]+)\s*-->|\[src:\s*([a-zA-Z0-9_\-]+)\])`. If no citation is present, record `uncited_bullet` violation.
   - For LaTeX: Support `\item ...` and macro-style `\resumeItem{...}` / `\resumeItemNoBullet{...}`. Parse balanced braces for macros. Extract trailing `% src: <id>` from anywhere in the multi-line block. Strip LaTeX formatting commands (`\textbf{...}`, `\textit{...}`, `\emph{...}`, `\href{...}{...}`) and unescape (`\%` $\to$ `%`, `\$` $\to$ `$`, `\&` $\to$ `&`, `\_` $\to$ `_`). If no `% src:` is present, record `uncited_bullet` violation.
3. **Path-Confined Background Index & ID Resolution**:
   - Crawl `--background` directory recursively for `.md` files.
   - Read frontmatter `id:` attribute. Raise `DuplicateBackgroundIdError` if duplicate IDs are detected across distinct files.
   - Restrict citation charset to `^[a-zA-Z0-9_\-]+$`. Reject any citation with `..`, slashes, or special path characters.
   - Check `demo: true` in resolved note frontmatter. If present and `--allow-demo` is NOT supplied, raise `DemoCitationInProductionError`.
4. **Pure Python Deterministic Lemmatizer & Action Verb Tiers**:
   - Suffix stripping and irregular past-tense lookup:
     - Irregulars: `built` $\to$ `build`, `led` $\to$ `lead`, `assisted` $\to$ `assist`, `reduced` $\to$ `reduce`, `benchmarked` $\to$ `benchmark`, `architected` $\to$ `architect`, `developed` $\to$ `develop`, `analyzed` $\to$ `analyze`, `deployed` $\to$ `deploy`, `engineered` $\to$ `engineer`, `spearheaded` $\to$ `spearhead`, `created` $\to$ `create`, `optimized` $\to$ `optimize`.
     - Algorithmic regular suffix stripping: `-ing`, `-ed`, `-es`, `-s`.
   - Tier Hierarchy:
     - Tier 1 (Leadership / Architecture): `architect`, `lead`, `spearhead`, `found`, `direct`, `design`, `pioneer`, `oversee`.
     - Tier 2 (Core Implementer / Engineering): `build`, `develop`, `implement`, `engineer`, `optimize`, `create`, `benchmark`, `maintain`, `scale`, `refactor`, `deploy`, `train`, `automate`.
     - Tier 3 (Support / Assistance / Collaboration): `assist`, `support`, `contribute`, `help`, `participate`, `shadow`, `aid`, `collaborate`.
     - Tier 4 (Analytical / Evaluation / Research): `analyze`, `research`, `evaluate`, `investigate`, `audit`, `survey`, `document`.
   - **Untiered Verb Rule**: If a leading verb is not present in Tiers 1–4, flag as `UNKNOWN_VERB_TIER` (fails mechanical gate; requires adding to taxonomy or human review).
5. **Claim-Level Grounding (Candidate Role vs Subordinate/Outcome Verbs)**:
   - Extract the bullet's leading action verb.
   - In the cited background note, identify the candidate's personal role verb (e.g. "Assisted with benchmarking..." $\implies$ Role Verb is `assist` [Tier 3]).
   - Rule: Subordinate gerunds following "assisted with", "supported with", or "contributed to" do NOT elevate the candidate's role tier.
   - Rule: Passive constructions ("was built by X", "designed under supervision of Y") do not license Tier 1/2 for the candidate.
   - If bullet claims Tier 2 ("Built") or Tier 1 ("Architected") while candidate's role verb in the cited note is Tier 3 ("Assisted"), flag `VerbEscalationViolation`.
6. **Token-Normalized Metric Verification**:
   - Extract numbers and canonicalize:
     - `k` $\to \times 10^3$, `M`/`m` $\to \times 10^6$, `B`/`b` $\to \times 10^9$.
     - Percentages (`%` and `percent`).
     - Currency symbols (`$` and `USD`).
   - Every normalized metric in the resume bullet must match a normalized metric in the cited background note.
7. **Technical Term Grounding**:
   - Extract technical terms from the bullet using `taxonomy.extract_technical_terms`.
   - Every technical term in the bullet must exist in the cited background note's extracted technical terms.
8. **Enforce Gate in `compile_cv.py`**:
   - In `002-cv/scripts/compile_cv.py`, run `verify_integrity.py` before executing PDF compilation. If integrity violations exist, terminate with exit code 1 and display violations.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_verify_integrity.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/verify_integrity.py 002-cv/scripts/compile_cv.py tests/test_verify_integrity.py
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
4. Update docstring and CLI help: Label accurately as "ATS Format & Technical Taxonomy Overlap Scanner" (no claim of 100% ATS guarantee).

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
- Create: `.piiignore`
- Modify: `.gitignore`
- Test: `tests/test_check_pii.py`

- [ ] **Step 1: Write failing tests in `tests/test_check_pii.py` with runtime-constructed secrets**

```python
def test_scan_runtime_file_detects_real_secrets(tmp_path):
    from check_pii import scan_text_for_pii
    
    # Construct AWS key literal at runtime so tests/ is never flagged by the static scanner
    token_prefix = "AKIA"
    token_suffix = "IOSFODNN7EXAMPLE"
    secret_text = f'aws_secret = "{token_prefix}{token_suffix}"'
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

def test_staged_mode_scans_added_lines_only():
    from check_pii import parse_added_lines_from_diff
    # Diff showing removal of a secret and addition of a safe placeholder
    diff = """@@ -1,2 +1,2 @@
-aws_key = "AKIAOLDSECRET12345"
+aws_key = "ENV_AWS_KEY"
"""
    added = parse_added_lines_from_diff(diff)
    assert len(added) == 1
    assert "AKIAOLDSECRET" not in added[0]
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_check_pii.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `scripts/check_pii.py`, `install_hooks.py`, `.piiignore`, and `.gitignore`**

1. In `.gitignore`:
   - Add ignore patterns: `001-background/private/`, `001-background/credentials.*`, `**/*.secret`, `**/*.key`, `001-background/preferences.json`.
2. In `scripts/check_pii.py`:
   - Modes:
     - `--mode staged`: Runs `git diff --cached -U0`. Parses *added lines only* (lines starting with `+`, excluding `+++`). Removing PII is never blocked.
     - `--mode tracked`: Runs `git ls-files` and scans tracked non-binary files.
   - High-risk patterns:
     - Private keys (`BEGIN (?:RSA )?PRIVATE KEY`).
     - API tokens (GitHub `ghp_[A-Za-z0-9]{36}`, AWS `AKIA[0-9A-Z]{16}`, Slack `xox[baprs]-[0-9A-Za-z]{10,48}`).
     - Real SSN (`\b(?!000|666|9\d{2})\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b`).
   - Personal PII patterns:
     - Real emails: `\b[A-Za-z0-9._%+-]+@(?!example\.com|domain\.com|example\.org|example\.net|test\.com|invalid)[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b`.
     - Phone numbers: `(?:\+?1[-. ]?)?\(?([0-9]{3})\)?[-. ]?([0-9]{3})[-. ]?([0-9]{4})\b`, excluding North American test fiction range (`+1 555 0100` to `+1 555 0199`).
   - Allowlist & Baseline mechanism:
     - Read `.piiignore` (lines with paths, email regexes, or explicit tokens) and inline comments (`<!-- pii: allow -->`, `# pii: allow`).
3. In `scripts/install_hooks.py`:
   - Writes pre-commit hook script executing `python scripts/check_pii.py --mode staged` before git commit.
4. Document Incident Remediation Protocol:
   - Secret Rotation: If high-risk secret is committed, immediately invalidate at source provider.
   - History Scrubbing: Provide command: `git filter-repo --invert-paths --path <file>` or `bfg --replace-text`.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_check_pii.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add scripts/check_pii.py scripts/install_hooks.py .gitignore .piiignore tests/test_check_pii.py
git commit -m "feat(security): implement PII detector for tracked/staged files with hook installer and allowlisting"
```

---

### Task 7: Historical Pipeline Stage Tracking, CRM & Dedicated `pipeline-analytics.md`

**Files:**
- Create: `004-work-opportunities/scripts/pipeline_analytics.py`
- Create: `004-work-opportunities/pipeline-analytics.md`
- Modify: `.agents/skills/application-tracker/scripts/track_application.py`
- Test: `tests/test_pipeline_analytics.py`

- [ ] **Step 1: Write failing tests in `tests/test_pipeline_analytics.py`**

Test requirements:
1. `test_legacy_record_without_history_is_excluded_from_conversion_rates`: Unrecorded history is not fabricated with fake dates.
2. `test_funnel_reachability_skipped_stages_credit_preceding_funnel`: A record created directly at `interview` (e.g. recruiter inbound) correctly credits `applied (1)`, `oa_received (2)`, `screening (3)`, and `interview (4)`.
3. `test_terminal_statuses_properly_accounted`: Records with status `rejected`, `withdrawn`, or `ghosted` terminate the pipeline at their recorded stage.
4. `test_atomic_write_and_stale_lock_recovery`: `LockedAtomicWriter` recovers from a stale lock older than 60 seconds and writes atomically using tempfile + `os.replace`.
5. `test_stage_specific_stale_detection`: Detects stale `applied` (>14 days), stale `oa_received` (>7 days), and stale `interview` (>10 days).

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_pipeline_analytics.py -v`
Expected: FAIL

- [ ] **Step 3: Implement atomic history tracking and dedicated analytics note**

1. In `track_application.py`:
   - Implement `LockedAtomicWriter` context manager:
     - Acquires `opportunities.json.lock`. If lockfile exists and `mtime` > 60 seconds old, break stale lock with a warning.
     - Writes to temp file `opportunities.json.tmp.<pid>` in same directory, flushes and `fsync`s.
     - Atomically replaces via `os.replace(tmp_path, target_path)`.
   - On status transitions: append `{"status": new_status, "date": date_iso}` to `history` list.
2. In `pipeline_analytics.py`:
   - Define Stage Hierarchy:
     `wishlist (0)` $\to$ `applied (1)` $\to$ `oa_received (2)` $\to$ `screening (3)` $\to$ `interview (4)` $\to$ `offer (5)`.
     Terminal statuses: `rejected`, `withdrawn`, `ghosted`.
   - Monotonic Reachability Calculation:
     Any opportunity whose current status or history reached stage $S$ credits all prior stages $k \le S$.
   - Compute conversion rates only on records with non-empty `history`. Exclude legacy untracked records from conversion metrics.
   - Stage-specific Stale Detection:
     - `applied`: > 14 days without movement $\to$ Stale (Follow-up Recommended).
     - `oa_received`: > 7 days without movement $\to$ OA Pending.
     - `interview`: > 10 days without movement $\to$ Interview Pending.
     - History-less legacy records: Skip stale warnings to prevent false alerts.
   - Output to dedicated note: `004-work-opportunities/pipeline-analytics.md` (preserves `application-pipeline.md` Kanban).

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
3. Emit structured terminal table with clear indicators.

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

### Task 9: Candidate-Conditioned Hard-Gated Opportunity Evaluation

**Files:**
- Modify: `001-background/candidate_profile.py`
- Create: `001-background/preferences.example.json`
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_candidate_profile.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py` and `tests/test_candidate_profile.py`**

Test requirements:
1. `test_candidate_profile_schema_fields`: Loads `citizenship` list, `requires_visa_sponsorship` boolean, and `has_security_clearance` boolean from preferences JSON.
2. `test_sponsorship_denial_matrix`: Tests full matrix of canonical phrasings:
   - "No visa sponsorship"
   - "sponsorship is not available"
   - "we do not sponsor"
   - "unable to sponsor" (without direct object)
   - "will not sponsor visas" (plural)
   - Disqualifies ONLY when candidate has `requires_visa_sponsorship: True`. If candidate is US Citizen (`requires_visa_sponsorship: False`), listing is NOT disqualified!
3. `test_citizenship_and_clearance_conditioned`:
   - "US citizenship required" disqualifies permanent resident or international, but permits US citizen.
   - "Active security clearance required" disqualifies candidate with `has_security_clearance: False`.
4. `test_citizenship_negation_scope`:
   - "No US citizenship required" and "US citizenship is not required" within 5 words do NOT disqualify non-citizens.
5. `test_calibrated_scoring_bounded_100`: Score is strictly within [0, 100] with orthogonal `confidence` field (`"high"` for full JD, `"medium"` for feed metadata).

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_scan_opportunities.py::test_sponsorship_denial_matrix -v`
Expected: FAIL

- [ ] **Step 3: Update `candidate_profile.py`, schema, and implement hard eligibility gates in `scan_opportunities.py`**

1. In `candidate_profile.py`:
   - Add granular fields to `DEFAULT_PROFILE`:
     `"citizenship": ["International"]`, `"requires_visa_sponsorship": True`, `"has_security_clearance": False`, `"us_work_authorization_status": "None"`.
   - Parse `preferences.json` mapping:
     `loc_visa.get("citizenship")`, `loc_visa.get("requires_visa_sponsorship")`, `loc_visa.get("has_security_clearance")`.
2. Create `001-background/preferences.example.json`:
   - Documented reference schema containing the granular authorization fields.
3. In `scan_opportunities.py`:
   - Multi-pattern Sponsorship Denial Regex Suite:
     ```python
     SPONSORSHIP_DENIAL_PATTERNS = [
         r'\bno\s+(?:visa\s+)?sponsorship\b',
         r'\b(?:visa\s+)?sponsorship\s+(?:is\s+)?(?:not\s+available|not\s+offered|not\s+provided)\b',
         r'\b(?:we\s+)?(?:do|does|will|cannot|can\s+not)\s+not\s+(?:provide\s+|offer\s+)?sponsor(?:ship)?\b',
         r'\bunable\s+to\s+sponsor(?:\s+(?:visas?|candidates?|work\s+authorization))?\b',
         r'\bnot\s+(?:currently\s+)?(?:offering|providing|supporting)\s+(?:visa\s+|work\s+authorization\s+)?sponsorship\b',
         r'\b(?:without|not)\s+requiring\s+(?:visa\s+)?sponsorship\b',
     ]
     ```
   - Negation-Scoped Citizenship / Clearance Patterns:
     - Ignore citizenship requirement if preceded or followed by negation within 5 words:
       `\b(?:no|not?|never|does\s+not)\s+(?:\w+\s+){0,3}(?:require\s+)?(?:us|u\.s\.)\s+citizenship\b` or `\b(?:us|u\.s\.)\s+citizenship\s+(?:is\s+)?not\s+required\b`.
   - Conditioned Gates:
     - Disqualify on sponsorship denial ONLY IF `profile.requires_visa_sponsorship is True`.
     - Disqualify on US citizenship requirement ONLY IF `"US" not in profile.citizenship`.
     - Disqualify on security clearance requirement ONLY IF `profile.has_security_clearance is False`.
   - Preserved Evidence: Store `status = "non-eligible"`, `score = 0`, `disqualification_reason`, and `disqualification_evidence`.
   - Calibrated 0–100 Scoring with confidence tagging.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_scan_opportunities.py tests/test_candidate_profile.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 001-background/candidate_profile.py 001-background/preferences.example.json 004-work-opportunities/scripts/scan_opportunities.py tests/test_candidate_profile.py tests/test_scan_opportunities.py
git commit -m "feat(scout): implement candidate-conditioned hard eligibility gates and calibrated 0-100 scoring"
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
2. `python scripts/verify_integrity.py` deterministically confirms citations, numbers, and verb tiers. If verification fails, compilation is blocked.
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

- [ ] **Step 1: Create `.github/workflows/ci.yml` with explicit negative exit inversion**

Run on every push and pull request:
1. Checkout repository.
2. Set up Python 3.11 with pip caching.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run test suite: `pytest tests/ -v`.
5. Run PII scan on tracked files: `python scripts/check_pii.py --mode tracked`.
6. Run ground-truth auditor on static fixtures with explicit negative check inversion:
   ```yaml
   - name: Run Ground-Truth Auditor on Fixtures
     run: |
       python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo
       python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo
       # Negative fixture: Must fail with exit code 1; inverted in bash to succeed CI
       if python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_unverified_metric.md --background tests/fixtures/demo_vault/ --allow-demo; then
         echo "ERROR: verify_integrity unexpectedly passed on unverified metric fixture!"
         exit 1
       else
         echo "SUCCESS: verify_integrity correctly failed on unverified metric fixture."
       fi
   ```

- [ ] **Step 2: Update README.md with truthful claims**

1. Replace static "ATS 100% Parseable" badge with dynamic CI status and accurate copy: `ATS-Optimized Layout & Section Formatter`.
2. Add disclaimer: "CareerVault designs resumes adhering strictly to ATS formatting best practices (single-column, standard headings, parseable contact metadata). No software can guarantee third-party commercial ATS outcomes."
3. Document the new `--doctor` flag and test suite commands.

- [ ] **Step 3: Commit changes**

```bash
git add .github/workflows/ci.yml README.md
git commit -m "ci: add GitHub Actions workflow with inverted negative gate and update README with truthful ATS formatting claims"
```

---

## Final Verification & Quality Gate

1. **Pytest Suite**: `pytest tests/ -v` (100% passing across all baseline and new tests).
2. **PII Safety Audit**: `python scripts/check_pii.py --mode tracked` (Pass with 0 secrets detected; runtime tokens in tests do not trip scan).
3. **Deterministic Ground-Truth Audit**:
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo` (Must PASS).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo` (Must PASS).
   - Negative fixture execution fails with code 1.
4. **Offline Doctor Check**: `python setup_vault.py --doctor` (Pass).
5. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working directory.
