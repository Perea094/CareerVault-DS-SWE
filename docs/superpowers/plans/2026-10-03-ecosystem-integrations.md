# Open-Source Ecosystem Integrations (Milestone 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Combine the verified core strengths of existing open-source career tools (`srbhr/Resume-Matcher`, `santifer/career-ops`, and `MadsLorentzen/ai-job-search`) into CareerVault: a shared Data Science and Software Engineering technical taxonomy, an ATS keyword overlap scanner, an offline-safe environment doctor diagnostic suite, an adversarial Drafter-Reviewer tailoring workflow, and cross-harness multi-agent CLI portability.

**Architecture:** A modular Python engine within an Obsidian Markdown vault. Milestone 1 establishes the upstream integration foundation:
1. `taxonomy.py`: Shared canonical technical taxonomy adapted from `Resume-Matcher` with punctuation lookaheads (`C++`, `C#`, `.NET`), context gating for short names (`Go`, `R`, `C`), and an Apache 2.0 §4(b) modification notice.
2. `validate_ats.py`: Keyword overlap scanner adapted from `Resume-Matcher` comparing resume technical terms against job descriptions.
3. `setup_vault.py --doctor`: Diagnostic environment checker adapted from `career-ops` separating required dependencies from optional compilers, with an offline-safe test mode.
4. `adversarial-recruiter-reviewer-prompt.md`: 2-agent tailoring workflow adapted from `ai-job-search` coupling the Drafter to a rigorous Reviewer audit.
5. Canonical multi-agent CLI entry points (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`) establishing universal, cross-platform instructions.

**Tech Stack:** Python 3.11+, pytest, pdfplumber, pypdfium2, Obsidian Markdown.

---

## Upstream Capability Matrix (Milestone 1 Scope)

| Upstream Project & License | Author & Repository | Upstream Capability | Milestone 1 Resolution | Adaptation Scope |
|---|---|---|---|---|
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`srbhr/Resume-Matcher` | Curated technical keyword dictionaries & taxonomy | **ADAPT** | Extract canonical Data Science & SWE keywords into `002-cv/scripts/taxonomy.py`. Add punctuation lookaheads (`C++`, `C#`, `.NET`), context gating (`Go`, `R`, `C`), and Apache 2.0 §4(b) notice. |
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`srbhr/Resume-Matcher` | Resume vs. JD keyword overlap comparison | **ADAPT** | Port into `002-cv/scripts/validate_ats.py` (`compare_resume_to_jd`) for deterministic keyword matching without vector DB overhead. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Diagnostic environment doctor (`--doctor`) | **ADAPT** | Port diagnostic concepts into `setup_vault.py` (`run_doctor_diagnostics`) with offline-safe test execution and separation of required vs. optional tools. |
| **ai-job-search**<br>`MIT` | Mads Lorentzen<br>`MadsLorentzen/ai-job-search` | Drafter-Reviewer prompting pattern | **ADAPT** | Adapt into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and `.agents/skills/tailored-cv/SKILL.md`. |
| **Resume-Matcher** | Saurabh Rai | Vector DB (Qdrant/Chroma) & Streamlit UI | **DEFER** | Deferred to keep CareerVault lightweight (~2GB saved) and CLI-native. |
| **RenderCV / Typst** | Upstream Ecosystem | Alternate typesetting backends | **DEFER** | Deferred in favor of Markdown-first drafting with LaTeX final compilation. |

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Upstream license texts (Apache 2.0, MIT) & adaptation notices
├── AGENTS.md                                                 # Canonical universal agent instructions (truthful claims)
├── CLAUDE.md                                                 # Claude Code entry point importing AGENTS.md & skill mapping
├── GEMINI.md                                                 # Gemini entry point referencing AGENTS.md
├── pytest.ini                                                # Explicit pythonpath configuration for test runner
├── setup_vault.py                                            # Added offline-safe --doctor diagnostic suite
├── 002-cv/
│   └── scripts/
│       ├── taxonomy.py                                       # Shared canonical taxonomy (~150+ terms) & Apache §4b notice
│       └── validate_ats.py                                   # Keyword overlap scanner consuming taxonomy.py
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt
├── .agents/
│   └── skills/
│       └── tailored-cv/
│           └── SKILL.md                                      # Tailored CV skill updated with Drafter-Reviewer loop
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI for pytest, doctor, and truthful claims
└── tests/
    ├── test_taxonomy.py                                      # Unit tests for shared taxonomy, lookaheads & context gating
    ├── test_validate_ats.py                                  # Unit tests for keyword overlap scanner consuming taxonomy
    └── test_setup_vault.py                                   # Unit tests for offline-safe doctor diagnostics
```

---

## Task 0: Pytest Configuration & Baseline Verification

**Files:**
- Create: `pytest.ini`

- [ ] **Step 1: Ground existing script paths and create `pytest.ini`**

Inspect repository to verify test paths.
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

- [ ] **Step 2: Run baseline test suite to verify 79 tests pass**

Run: `pytest tests/ -v` (or `py -3.11 -m pytest tests/ -v` on Windows).
Expected: 79 passed.

- [ ] **Step 3: Commit changes**

```bash
git add pytest.ini
git commit -m "chore(test): configure verified pytest pythonpath"
```

---

## Task 1: Legal Attribution & Verified Upstream Licenses

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md` with complete license texts and adaptation boundaries**

Include full license texts, upstream authors, repository URLs, and explicit adaptation notes:
1. `Resume-Matcher` (Copyright 2024 Saurabh Rai, `srbhr/Resume-Matcher`): Apache 2.0 full text.
   - Adaptation Notice: "Technical keyword lists and taxonomy entities extracted and adapted into `002-cv/scripts/taxonomy.py`. Keyword overlap concepts adapted into `002-cv/scripts/validate_ats.py`. No vector database or UI code is copied."
2. `career-ops` (Copyright 2024 Santiago Fernández de Valderrama, `santifer/career-ops`): MIT License full text.
   - Adaptation Notice: "Doctor environment diagnostics adapted into `setup_vault.py`. Opportunity evaluation concepts adapted into `scan_opportunities.py`."
3. `ai-job-search` (Copyright 2024 Mads Lorentzen, `MadsLorentzen/ai-job-search`): MIT License full text.
   - Adaptation Notice: "Adversarial Drafter-Reviewer prompt structure adapted into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and `.agents/skills/tailored-cv/SKILL.md`."

- [ ] **Step 2: Commit changes**

```bash
git add THIRD_PARTY_LICENSES.md
git commit -m "docs: add third-party license texts and explicit adaptation boundaries"
```

---

## Task 2: Multi-Agent CLI Portability (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)

**Files:**
- Modify: `AGENTS.md`
- Create: `CLAUDE.md`
- Modify: `GEMINI.md`

- [ ] **Step 1: Update canonical `AGENTS.md` with universal rules and truthful claims**

In `AGENTS.md`:
Full self-contained instructions:
- Core principles: Markdown-first, LaTeX final, flat YAML Obsidian properties, non-numeric tags.
- Truthful claims: Mechanical verification of cited claims (no unverifiable claims like "zero hallucination" or "100% factual integrity").
- Universal test command: `pytest tests/ -v`.
- Directory overview.

- [ ] **Step 2: Create `CLAUDE.md` and update `GEMINI.md`**

In `CLAUDE.md`:
Import `AGENTS.md` and provide explicit CLI script mappings for Claude Code:
- Tailor CV: `python .agents/skills/tailored-cv/scripts/...` or interactive workflow.
- Validate ATS: `python 002-cv/scripts/validate_ats.py`.
- Run tests: `pytest tests/ -v`.
In `GEMINI.md`:
Reference `AGENTS.md`.

- [ ] **Step 3: Commit changes**

```bash
git add AGENTS.md CLAUDE.md GEMINI.md
git commit -m "fix(agents): establish canonical AGENTS.md with cross-harness CLI routing"
```

---

## Task 3: Shared Canonical Technical Taxonomy (`002-cv/scripts/taxonomy.py`)

**Files:**
- Create: `002-cv/scripts/taxonomy.py`
- Create: `tests/test_taxonomy.py`

- [ ] **Step 1: Write failing tests in `tests/test_taxonomy.py`**

Test requirements:
1. `test_context_gating_rejects_common_words`: "Go to the office", "Go-to-market strategy", "R&D", "Vitamin C", and "react to feedback" are NOT matched as technologies.
2. `test_bare_node_vs_nodejs`: Matches `Node.js` and `NodeJS`, but rejects bare "Node" when used as "cluster node", "worker node", or "graph node".
3. `test_special_character_lookaheads`: Correctly extracts `C++`, `C#`, `Node.js`, `.NET`, `React.js`.
4. `test_delimiter_and_slash_adjacency`: Matches `Go/Python`, `Python, Go, Java`, `R programming`, `R language`, `C/C++`.
5. `test_alias_normalization`: Normalizes `postgres` $\to$ `postgresql`, `k8s` $\to$ `kubernetes`, `golang` $\to$ `go`.
6. `test_domain_coverage`: Covers ~150+ core DS/ML/SWE terms (PyTorch, TensorFlow, Scikit-Learn, Ray, TensorRT, OpenCV, YOLO, CUDA, Docker, Kubernetes, Kafka, Spark, Airflow, Snowflake, Pandas, NumPy, Git, Linux, FastAPI).

```python
import pytest
from taxonomy import extract_technical_terms, normalize_alias

def test_context_gating_rejects_common_words():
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

def test_special_character_lookaheads_and_delimiters():
    tech_text = "Requirements: C++, C#, Node.js, React.js, Golang, R programming, PostgreSQL, Python, Go/Docker."
    terms = extract_technical_terms(tech_text)
    assert "c++" in terms
    assert "c#" in terms
    assert "node.js" in terms
    assert "react" in terms
    assert "go" in terms
    assert "r" in terms
    assert "postgresql" in terms
    assert "python" in terms
    assert "docker" in terms

def test_alias_normalization():
    assert normalize_alias("postgres") == "postgresql"
    assert normalize_alias("k8s") == "kubernetes"
    assert normalize_alias("golang") == "go"
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_taxonomy.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'taxonomy'`

- [ ] **Step 3: Implement `002-cv/scripts/taxonomy.py` with Apache §4(b) Notice**

Implementation details:
1. Prominent in-file Apache 2.0 §4(b) modification notice:
   ```python
   # Copyright 2024 Saurabh Rai (Resume-Matcher).
   # Adapted under the Apache License, Version 2.0 on 2026-10-03 by CareerVault.
   # Prominent Notice: Modified to extract technical terms into a standalone taxonomy with context-gated lookaheads and alias normalization.
   ```
2. Curated Technical Dictionary & Aliases (~150+ terms across Languages, ML/AI, Data Systems, Cloud/DevOps).
3. Lookahead/lookbehind patterns:
   - `C++`: `(?<![\w#+])C\+\+(?![\w#+])`
   - `C#`: `(?<![\w#+])C#(?![\w#+])`
   - `Node.js`: `(?<!\w)(?:Node\.js|NodeJS)(?!\w)`
   - `.NET`: `(?<!\w)\.NET(?!\w)`
4. Context-gated disambiguation:
   - `Go`: Match only `\bGolang\b`, slash-adjacent `(?:Go/|/Go)`, or `\bGo\b` when surrounded by programming list delimiters (`,\s*Go\b`, `\bGo\s*,`). Reject `\bgo-to-market\b`, sentence-initial `^Go\b`, and `\bgo\s+to\b`.
   - `R`: Match only `\bR\s*(?:language|programming|script|package|studio)\b` or slash-adjacent `R/Python`. Reject `R&D` and single letter `R`.
   - `C`: Match only `\bC\s*(?:programming|language)\b` or `\bC/C\+\+\b`. Reject single letter `C`.
   - `React`: Match `React\.js`, `ReactJS`, or `\bReact\b` preceded/followed by frontend context. Reject `react to`.
5. Export: `extract_technical_terms(text: str) -> Set[str]`, `normalize_alias(term: str) -> str`.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_taxonomy.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with context gating and Apache license notice"
```

---

## Task 4: ATS Technical Keyword Overlap Scanner (`002-cv/scripts/validate_ats.py`)

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing test in `tests/test_validate_ats.py`**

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
Expected: FAIL with `ImportError: cannot import name 'compare_resume_to_jd'`

- [ ] **Step 3: Implement `compare_resume_to_jd` in `validate_ats.py` consuming `taxonomy.py`**

1. Import `extract_technical_terms` from `taxonomy.py`.
2. Implement `compare_resume_to_jd(resume_text: str, jd_text: str) -> Dict[str, Any]`:
   - Extracts resume skills and JD skills using `taxonomy.extract_technical_terms`.
   - Computes: `matched_skills = sorted(list(resume_skills & jd_skills))`, `missing_skills = sorted(list(jd_skills - resume_skills))`.
   - `overlap_ratio = len(matched_skills) / max(len(jd_skills), 1)`.
3. Add `--job-description` flag to `validate_ats.py` CLI parser.
4. Update docstring and CLI help: Label accurately as "ATS Format & Technical Keyword Overlap Scanner".

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_validate_ats.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): integrate shared taxonomy keyword overlap scanner into validate_ats.py"
```

---

## Task 5: Vault Diagnostics Doctor Suite (`setup_vault.py --doctor`)

**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing test in `tests/test_setup_vault.py`**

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
Expected: FAIL with `ImportError: cannot import name 'run_doctor_diagnostics'`

- [ ] **Step 3: Implement `run_doctor_diagnostics` in `setup_vault.py`**

1. Separate **Required Checks** from **Optional Tooling**:
   - Required: Python $\ge 3.11$, `pytest`, `pypdfium2`, `pdfplumber`.
   - Optional: At least one LaTeX compiler (`tectonic`, `pdflatex`, `xelatex`), Obsidian CLI in PATH (`Obsidian.com`). Optional tools never fail the core diagnostic.
2. Network check:
   - Off by default in programmatic calls (`check_network=False`).
   - Enabled via `--check-network` on the CLI.
3. Add `--doctor` flag to `setup_vault.py` CLI parser.
4. Emit structured terminal output with clean green/yellow indicators.

- [ ] **Step 4: Run test to verify pass**

Run: `pytest tests/test_setup_vault.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(setup): implement vault doctor with offline-safe test mode and optional tool separation"
```

---

## Task 6: Adversarial Drafter-Reviewer CV Tailoring Workflow

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `adversarial-recruiter-reviewer-prompt.md`**

Incorporate `ai-job-search` Drafter-Reviewer pattern:
- **Drafter Role**: Selects background notes from `001-background/` matching JD requirements and drafts 1-page CV with citations.
- **Reviewer Role**: Rigorously audits the draft:
  - Technical Overlap: Runs `validate_ats.py --job-description <jd_file>`.
  - Claim Rigor: Verifies that claimed metrics, tools, and roles correspond directly to cited background notes.
  - Action Verb Strength: Checks for strong active voice without inflated leadership claims.
  - Generates revision critique before approving the resume for compilation.

- [ ] **Step 2: Update `.agents/skills/tailored-cv/SKILL.md`**

Document the 2-agent loop:
1. Drafter maps background experiences to JD requirements with explicit citations.
2. Reviewer executes qualitative and keyword overlap audit via `validate_ats.py`.
3. Candidate or agent approves final draft before LaTeX compilation.

- [ ] **Step 3: Commit changes**

```bash
git add 003-extra/prompts/adversarial-recruiter-reviewer-prompt.md .agents/skills/tailored-cv/SKILL.md
git commit -m "feat(skills): introduce adversarial drafter-reviewer workflow adapted from ai-job-search"
```

---

## Task 7: CI Quality Gates & Truthful Documentation Verification

**Files:**
- Create: `.github/workflows/ci.yml`
- Modify: `README.md`

- [ ] **Step 1: Create `.github/workflows/ci.yml`**

Run on every push and pull request:
1. Checkout repository.
2. Set up Python 3.11 with pip caching.
3. Install dependencies: `pip install -r requirements.txt`.
4. Run test suite: `pytest tests/ -v`.
5. Run offline doctor check: `python setup_vault.py --doctor`.
6. Verify truthful documentation (no unverifiable marketing phrases):
   ```yaml
   - name: Verify Truth in Advertising Claims
     run: |
       ! grep -rEi "zero[\s-]hallucination|100% factual integrity|grounded 100%|hallucination[\s-]free|100% accurate" \
         README.md AGENTS.md CLAUDE.md GEMINI.md .agents/skills/ 003-extra/prompts/
   ```

- [ ] **Step 2: Update `README.md` with truthful claims**

1. Replace static "ATS 100% Parseable" badge with dynamic CI status and accurate copy: `ATS-Optimized Layout & Keyword Overlap Scanner`.
2. Add disclaimer: "CareerVault designs resumes adhering strictly to ATS formatting best practices (single-column, standard headings, parseable contact metadata). No software can guarantee third-party commercial ATS outcomes."
3. Document the new `--doctor` flag and test suite commands.

- [ ] **Step 3: Commit changes**

```bash
git add .github/workflows/ci.yml README.md
git commit -m "ci: add GitHub Actions workflow and update README with truthful claims"
```

---

## Milestone 1 Final Verification Gate

1. **Pytest Suite**: `pytest tests/ -v` (100% passing across all baseline 79 tests + new tests).
2. **Offline Doctor Check**: `python setup_vault.py --doctor` (Passes).
3. **Keyword Overlap Scan**: `python 002-cv/scripts/validate_ats.py --resume 002-cv/template.tex --job-description ...` runs cleanly.
4. **Documentation Claims Guard**: `! grep -rEi "zero[\s-]hallucination|100% factual integrity|grounded 100%|hallucination[\s-]free|100% accurate" README.md AGENTS.md CLAUDE.md GEMINI.md .agents/skills/ 003-extra/prompts/` passes.
5. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working tree.

---

## Subsequent Milestones (Roadmap)

- **Milestone 2: Ground-Truth Mechanical Gate & Note Attestation**: Cryptographic SHA-256 body attestation (`scripts/attest_notes.py`), deterministic mechanical bullet gate (`scripts/verify_integrity.py`), Google XYZ role-clause extraction, activity class gating, metric context binding, and MD $\to$ TeX citation propagation.
- **Milestone 3: Candidate-Conditioned Eligibility Evaluation**: Granular profile schema (`citizenship`, `requires_visa_sponsorship`, `has_security_clearance`), comprehensive sponsorship denial regex suite, and confidence-aware soft gating on SimplifyJobs feed flags.
- **Milestone 4: Multi-Writer Concurrency & Funnel Analytics**: Shared `LockedDatabase` with merge-only lock scoping, UUID stale takeover, optimistic version fencing, and non-fabricating funnel analytics.
- **Milestone 5: PII Security Guard & Pre-Commit Hook**: Staged/tracked PII scanner with pattern-scoped recruiter exemptions and candidate allowlisting.
