# Ecosystem Integrations Implementation & Future Roadmap Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate proven open-source technologies (Resume-Matcher keyword NLP matching, RenderCV Typst typesetting engine, JobSpy multi-board scraping, career-ops 10-dimensional scoring, ai-job-search adversarial reviewer loop, and JSON Resume schema import) into CareerVault-DS-SWE to maximize candidate success with zero ungrounded hallucinations and zero SaaS lock-in.

**Architecture:** A modular adapter architecture extending CareerVault's Python automation engine and Obsidian Markdown vault. External libraries (`python-jobspy`, `typst`) are integrated as optional pip dependencies, while algorithms (skill extraction regex, scoring rubrics, prompt workflows, JSON schema bridges) are adapted natively with full legal attribution under MIT and Apache 2.0 licenses.

**Tech Stack:** Python 3.11+, Typst, regex/NLP matching, python-jobspy, pytest, pypdfium2, Obsidian Markdown.

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Legal notices & attributions (MIT, Apache 2.0)
├── requirements.txt                                          # Updated dependencies (typst, python-jobspy)
├── setup_vault.py                                            # Added --doctor diagnostic suite
├── 001-background/
│   └── scripts/
│       └── import_jsonresume.py                              # JSON Resume -> 001-background/ Markdown converter
├── 002-cv/
│   ├── template.typ                                          # Modern single-page Typst resume template
│   └── scripts/
│       ├── compile_cv.py                                     # Extended with Typst compilation + PNG preview
│       └── validate_ats.py                                   # Extended with --job-description keyword matcher
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt rubric
├── 004-work-opportunities/
│   └── scripts/
│       ├── adapters/
│       │   └── jobspy_adapter.py                             # Live multi-board scraper (LinkedIn, Indeed)
│       ├── scan_opportunities.py                             # Upgraded with 10-dimensional scoring
│       └── pipeline_analytics.py                             # Application funnel conversion statistics
└── tests/
    ├── test_validate_ats.py                                  # Tests for keyword overlap & skill match
    ├── test_compile_cv.py                                    # Tests for Typst compiler detection & rendering
    ├── test_setup_vault.py                                   # Tests for vault doctor diagnostics
    ├── test_jobspy_adapter.py                                # Tests for live scraper normalization
    ├── test_import_jsonresume.py                             # Tests for JSON Resume mapping
    └── test_pipeline_analytics.py                            # Tests for conversion rate calculations
```

---

## Phase 1: Immediate Implementation Plan (TDD & High-Impact Quick Wins)

### Task 1: Legal Attribution & Third-Party License Documentation

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md`**

```markdown
# Third-Party Open Source Software Notices and Licenses

CareerVault-DS-SWE incorporates ideas, algorithms, and components from several outstanding open-source projects under permissive licenses. We gratefully acknowledge and credit the original authors:

---

## 1. Resume-Matcher
- **Author / Organization:** srbhr (https://github.com/srbhr/Resume-Matcher)
- **License:** Apache License 2.0
- **Usage in CareerVault:** Curated skill taxonomies, technical entity patterns, and keyword gap analysis in `002-cv/scripts/validate_ats.py`.

---

## 2. RenderCV
- **Author / Organization:** rendercv (https://github.com/rendercv/rendercv)
- **License:** MIT License
- **Usage in CareerVault:** Typst typesetting layout concepts and modern resume structure in `002-cv/template.typ` and `002-cv/scripts/compile_cv.py`.

---

## 3. JobSpy
- **Author / Organization:** speedyapply (https://github.com/speedyapply/JobSpy)
- **License:** MIT License
- **Usage in CareerVault:** Multi-board live scraping adapter and data normalization in `004-work-opportunities/scripts/adapters/jobspy_adapter.py`.

---

## 4. Career-Ops
- **Author / Organization:** Santiago Fernández (@santifer) / career-ops-hq (https://github.com/career-ops-hq/career-ops)
- **License:** MIT License
- **Usage in CareerVault:** 10-dimensional opportunity evaluation rubrics and system diagnostic patterns in `004-work-opportunities/scripts/scan_opportunities.py` and `setup_vault.py`.

---

## 5. ai-job-search
- **Author / Organization:** Mads Lorentzen (@MadsLorentzen) (https://github.com/MadsLorentzen/ai-job-search)
- **License:** MIT License
- **Usage in CareerVault:** Adversarial "Drafter-Reviewer" dual-agent verification pattern in `.agents/skills/tailored-cv/`.

---

## 6. JSON Resume
- **Author / Organization:** jsonresume.org (https://jsonresume.org)
- **License:** MIT License
- **Usage in CareerVault:** Universal schema specification mapping in `001-background/scripts/import_jsonresume.py`.
```

- [ ] **Step 2: Commit changes**

```bash
git add THIRD_PARTY_LICENSES.md
git commit -m "docs: add third-party open-source license attributions"
```

---

### Task 2: ATS Semantic Keyword & Skill Matcher (Inspired by Resume-Matcher)

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing tests in `tests/test_validate_ats.py`**

Add tests to `tests/test_validate_ats.py` verifying keyword extraction, target JD match rate, missing skills report, and metric density:

```python
def test_extract_technical_keywords():
    from validate_ats import extract_technical_keywords
    sample_jd = (
        "We are looking for a Data Scientist with strong Python, SQL, PyTorch, Docker, "
        "and AWS experience. Knowledge of Kubernetes, CI/CD, and PostgreSQL is required."
    )
    keywords = extract_technical_keywords(sample_jd)
    assert "python" in keywords
    assert "sql" in keywords
    assert "pytorch" in keywords
    assert "docker" in keywords
    assert "aws" in keywords
    assert "kubernetes" in keywords
    assert "postgresql" in keywords

def test_compare_resume_against_job_description():
    from validate_ats import compare_resume_to_jd
    resume_text = (
        "Software Engineer with experience in Python, SQL, Docker, and PostgreSQL. "
        "Built predictive models using Scikit-Learn. Reduced query latency by 45% across 2M records."
    )
    jd_text = "Looking for Python, SQL, Docker, Kubernetes, PyTorch, and AWS."
    
    result = compare_resume_to_jd(resume_text, jd_text)
    assert result["match_percentage"] > 0
    assert "python" in result["matched_skills"]
    assert "sql" in result["matched_skills"]
    assert "docker" in result["matched_skills"]
    assert "kubernetes" in result["missing_skills"]
    assert "pytorch" in result["missing_skills"]
    assert result["quantified_bullet_ratio"] > 0
```

- [ ] **Step 2: Run test to verify it fails**

Run: `py -3.11 -m pytest tests/test_validate_ats.py::test_extract_technical_keywords tests/test_validate_ats.py::test_compare_resume_against_job_description -v`
Expected: FAIL with `ImportError: cannot import name 'extract_technical_keywords'`

- [ ] **Step 3: Implement keyword matching and JD comparison in `002-cv/scripts/validate_ats.py`**

In `002-cv/scripts/validate_ats.py`:
1. Add curated technical skill taxonomy (languages, frameworks, databases, cloud, devops tools adapted from `Resume-Matcher`).
2. Add `extract_technical_keywords(text: str) -> List[str]`.
3. Add `calculate_metric_density(text: str) -> Dict[str, Any]` (detecting Google XYZ patterns: numbers, percentages, dollar amounts, ms/sec, scale multipliers).
4. Add `compare_resume_to_jd(resume_text: str, jd_text: str) -> Dict[str, Any]`.
5. Add `--job-description` (or `--jd`) argument to the CLI parser and include match results in JSON and text output.

- [ ] **Step 4: Run tests to verify they pass**

Run: `py -3.11 -m pytest tests/test_validate_ats.py -v`
Expected: 100% PASS (all existing tests + new tests)

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): add semantic keyword match and skill gap analyzer"
```

---

### Task 3: Lightning Typst Typesetting Engine & Template (Inspired by RenderCV)

**Files:**
- Create: `002-cv/template.typ`
- Modify: `002-cv/scripts/compile_cv.py`
- Modify: `requirements.txt`
- Test: `tests/test_compile_cv.py`

- [ ] **Step 1: Write failing tests in `tests/test_compile_cv.py`**

Add tests for Typst compiler detection, command building, and rendering:

```python
def test_detect_typst_compiler():
    from compile_cv import detect_typst_compiler
    # Should check either `typst` binary in PATH or `typst` python package
    available = detect_typst_compiler()
    assert isinstance(available, bool)

def test_build_compile_command_typst(tmp_path):
    from compile_cv import build_compile_command
    tex_or_typ = tmp_path / "resume.typ"
    tex_or_typ.touch()
    cmd = build_compile_command("typst", tex_or_typ, tmp_path)
    assert cmd[0] == "typst"
    assert "compile" in cmd
```

- [ ] **Step 2: Run test to verify it fails**

Run: `py -3.11 -m pytest tests/test_compile_cv.py::test_detect_typst_compiler tests/test_compile_cv.py::test_build_compile_command_typst -v`
Expected: FAIL with `ImportError: cannot import name 'detect_typst_compiler'`

- [ ] **Step 3: Create `002-cv/template.typ` & update `compile_cv.py`**

1. Create `002-cv/template.typ` - A clean, ATS-optimized, modern single-page resume layout using Typst syntax (resembling RenderCV's clean engineering layout with zero two-column parsing bugs).
2. In `compile_cv.py`:
   - Add `"typst"` to `SUPPORTED_COMPILERS`.
   - Support compiling `.typ` files either via CLI `typst compile <input> <output>` or dynamically via Python `import typst; typst.compile(...)`.
   - Update `--compiler` CLI flag to accept `typst`.
3. Add `typst>=0.11.0` to `requirements.txt`.

- [ ] **Step 4: Run tests to verify they pass**

Run: `py -3.11 -m pytest tests/test_compile_cv.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/template.typ 002-cv/scripts/compile_cv.py requirements.txt tests/test_compile_cv.py
git commit -m "feat(cv): integrate lightweight Typst typesetting engine alongside LaTeX"
```

---

### Task 4: Vault Health & Diagnostics Suite (`--doctor`) (Inspired by career-ops)

**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing tests in `tests/test_setup_vault.py`**

```python
def test_run_doctor_diagnostics():
    from setup_vault import run_doctor_diagnostics
    report = run_doctor_diagnostics()
    assert "python" in report
    assert "dependencies" in report
    assert "compilers" in report
    assert "feeds" in report
    assert isinstance(report["all_passed"], bool)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `py -3.11 -m pytest tests/test_setup_vault.py::test_run_doctor_diagnostics -v`
Expected: FAIL with `ImportError: cannot import name 'run_doctor_diagnostics'`

- [ ] **Step 3: Implement `run_doctor_diagnostics()` in `setup_vault.py`**

Add `--doctor` CLI argument to `setup_vault.py`.
The diagnostic suite will verify:
1. Python version ($\ge 3.11$).
2. Core dependencies installed (`pypdfium2`, `pdfplumber`, `pytest`, `fastapi`, `uvicorn`).
3. Compiler status (`typst`, `tectonic`, `pdflatex`, `xelatex`).
4. Obsidian CLI status (`Obsidian.com` in PATH).
5. Ground truth integrity (`001-background/preferences.json` and profile readability).
6. Opportunity feed connectivity (pinging raw GitHub URLs in `sources.json`).
Print a clean ASCII / emoji report table.

- [ ] **Step 4: Run test to verify it passes**

Run: `py -3.11 -m pytest tests/test_setup_vault.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(setup): add vault doctor diagnostic suite"
```

---

## Phase 2: Autonomous Intelligence & Advanced Discovery

### Task 5: On-Demand Multi-Board Live Scraping Adapter via JobSpy

**Files:**
- Create: `004-work-opportunities/scripts/adapters/jobspy_adapter.py`
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Modify: `requirements.txt`
- Test: `tests/test_jobspy_adapter.py`

- [ ] **Step 1: Write failing tests in `tests/test_jobspy_adapter.py`**

```python
def test_jobspy_adapter_normalization():
    from adapters.jobspy_adapter import normalize_jobspy_job
    mock_jobspy_row = {
        "title": "Machine Learning Engineer",
        "company": "Anthropic",
        "job_url": "https://www.linkedin.com/jobs/view/12345",
        "location": "San Francisco, CA",
        "is_remote": True,
        "date_posted": "2026-10-01",
        "min_amount": 160000,
        "max_amount": 220000,
        "currency": "USD",
        "description": "Building next-generation LLM systems."
    }
    normalized = normalize_jobspy_job(mock_jobspy_row, source_name="LinkedIn")
    assert normalized["role"] == "Machine Learning Engineer"
    assert normalized["company"] == "Anthropic"
    assert normalized["url"] == "https://www.linkedin.com/jobs/view/12345"
    assert "San Francisco" in normalized["location"]
    assert normalized["is_remote"] is True
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_jobspy_adapter.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `jobspy_adapter.py` and `--live` flag in `scan_opportunities.py`**

1. Create `004-work-opportunities/scripts/adapters/jobspy_adapter.py`:
   - Safely import `jobspy.scrape_jobs`.
   - Function `fetch_live_jobs(search_term: str, location: str, results_wanted: int = 15, sites: list = None) -> list`.
   - Normalize output into CareerVault's canonical schema.
2. In `scan_opportunities.py`:
   - Add `--live` flag with `--query` and `--live-location`.
   - When `--live` is provided, invoke `fetch_live_jobs` and tier listings dynamically against `preferences.json`.
3. Add `python-jobspy` to `requirements.txt`.

- [ ] **Step 4: Run test to verify pass**

Run: `py -3.11 -m pytest tests/test_jobspy_adapter.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/adapters/jobspy_adapter.py 004-work-opportunities/scripts/scan_opportunities.py requirements.txt tests/test_jobspy_adapter.py
git commit -m "feat(scout): add JobSpy live multi-board scraper adapter"
```

---

### Task 6: Adversarial "Drafter-Reviewer" Agent Skill Workflow (Inspired by ai-job-search)

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `adversarial-recruiter-reviewer-prompt.md`**

Define the adversarial prompt rubric:
1. Role: Senior Principal Recruiter & Hiring Committee Bar Raiser.
2. Attack Criteria:
   - Check every bullet against `001-background/` for 100% factual grounding (reject hallucinations).
   - Enforce Google XYZ structure (`Accomplished [X], measured by [Y], by doing [Z]`).
   - Check ATS single-page word budget (350–700 words max).
   - Penalize generic buzzwords ("synergized", "hard worker", "passionate").
   - Output structured PASS/FAIL critique and required line-by-line revisions.

- [ ] **Step 2: Update `.agents/skills/tailored-cv/SKILL.md`**

Add instructions for running a 2-stage subagent workflow:
- Step 1: Drafter generates initial CV draft from JD and `001-background/`.
- Step 2: Reviewer audits draft using `adversarial-recruiter-reviewer-prompt.md`.
- Step 3: Drafter incorporates revisions before presenting to candidate.

- [ ] **Step 3: Commit changes**

```bash
git add 003-extra/prompts/adversarial-recruiter-reviewer-prompt.md .agents/skills/tailored-cv/SKILL.md
git commit -m "feat(skills): introduce adversarial drafter-reviewer workflow in tailored-cv"
```

---

### Task 7: 10-Dimensional Weighted Opportunity Scoring Rubric (Inspired by career-ops)

**Files:**
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py`**

```python
def test_multidimensional_scoring_calculation():
    from scan_opportunities import calculate_opportunity_score
    mock_opp = {
        "company": "Google",
        "role": "Data Scientist Intern",
        "location": "Mountain View, CA",
        "terms": "Summer 2027",
        "description": "Python, SQL, Machine Learning, BigQuery, PyTorch.",
        "compensation": "$65/hr",
        "is_remote": False
    }
    score_data = calculate_opportunity_score(mock_opp)
    assert "total_score" in score_data
    assert "grade" in score_data  # e.g. "A", "B", "C"
    assert "breakdown" in score_data
    assert score_data["total_score"] >= 0 and score_data["total_score"] <= 100
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_scan_opportunities.py::test_multidimensional_scoring_calculation -v`
Expected: FAIL

- [ ] **Step 3: Implement 10-factor weighted scoring in `scan_opportunities.py`**

Implement scoring across:
1. Technical stack match (25 pts)
2. Compensation vs. candidate floor (20 pts)
3. Modality alignment (Remote/Hybrid/Onsite) (15 pts)
4. Visa / sponsorship viability (15 pts)
5. Graduation timeline fit (10 pts)
6. Company tier & prestige multiplier (15 pts)
Output integer score (0–100) and letter grade (A+, A, B, C, D, F).

- [ ] **Step 4: Run tests to verify pass**

Run: `py -3.11 -m pytest tests/test_scan_opportunities.py -v`
Expected: 100% PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/scan_opportunities.py tests/test_scan_opportunities.py
git commit -m "feat(scout): implement 10-dimensional opportunity evaluation rubric"
```

---

## Phase 3: Ecosystem Portability & Analytics

### Task 8: Universal JSON Resume & LinkedIn Data Bridge

**Files:**
- Create: `001-background/scripts/import_jsonresume.py`
- Test: `tests/test_import_jsonresume.py`

- [ ] **Step 1: Write failing tests in `tests/test_import_jsonresume.py`**

```python
def test_import_jsonresume_to_vault_markdown(tmp_path):
    from import_jsonresume import parse_jsonresume_to_notes
    sample_resume_json = {
        "basics": {
            "name": "Alex Candidate",
            "email": "alex@example.com",
            "profiles": [{"network": "GitHub", "url": "https://github.com/alex"}]
        },
        "work": [{
            "name": "Acme Corp",
            "position": "Software Engineer Intern",
            "startDate": "2025-06-01",
            "endDate": "2025-08-31",
            "summary": "Built distributed caching layer.",
            "highlights": ["Reduced latency by 35% using Redis"]
        }],
        "projects": [{
            "name": "NeuralSearch",
            "description": "Vector search engine using Qdrant and Python.",
            "highlights": ["Indexed 1M embeddings in <2 minutes"]
        }]
    }
    notes = parse_jsonresume_to_notes(sample_resume_json)
    assert len(notes["experiences"]) == 1
    assert len(notes["projects"]) == 1
    assert "Alex Candidate" in notes["profile"]["name"]
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_import_jsonresume.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `import_jsonresume.py`**

1. Parse official schema from `jsonresume.org`.
2. Convert work items into `001-background/experiences/<company>-<role>.md` using the Google XYZ blueprint.
3. Convert project items into `001-background/projects/<project>.md`.
4. Update `001-background/preferences.json` candidate profile.

- [ ] **Step 4: Run test to verify pass**

Run: `py -3.11 -m pytest tests/test_import_jsonresume.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add 001-background/scripts/import_jsonresume.py tests/test_import_jsonresume.py
git commit -m "feat(background): add JSON Resume standard importer"
```

---

### Task 9: Application Pipeline Funnel Analytics & Conversion Metrics

**Files:**
- Create: `004-work-opportunities/scripts/pipeline_analytics.py`
- Modify: `004-work-opportunities/application-pipeline.md`
- Test: `tests/test_pipeline_analytics.py`

- [ ] **Step 1: Write failing tests in `tests/test_pipeline_analytics.py`**

```python
def test_calculate_pipeline_funnel_metrics():
    from pipeline_analytics import calculate_funnel_metrics
    mock_db = {
        "opp-1": {"status": "applied", "company": "Apple"},
        "opp-2": {"status": "oa_received", "company": "Google"},
        "opp-3": {"status": "interview", "company": "Meta"},
        "opp-4": {"status": "rejected", "company": "Amazon"},
        "opp-5": {"status": "offer", "company": "Stripe"}
    }
    stats = calculate_funnel_metrics(mock_db)
    assert stats["total_tracked"] == 5
    assert stats["active_pipeline"] == 3
    assert stats["offer_rate_percent"] > 0
    assert "mermaid_funnel" in stats
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_pipeline_analytics.py -v`
Expected: FAIL

- [ ] **Step 3: Implement `pipeline_analytics.py`**

1. Read `opportunities.json`.
2. Tally counts for each of the 8 stages (`wishlist`, `applied`, `oa_received`, `screening`, `interview`, `offer`, `rejected`, `withdrawn`).
3. Compute conversion rates (Applied $\to$ Screen, Screen $\to$ Interview, Interview $\to$ Offer).
4. Generate a Mermaid funnel diagram embedded into `application-pipeline.md`.

- [ ] **Step 4: Run test to verify pass**

Run: `py -3.11 -m pytest tests/test_pipeline_analytics.py -v`
Expected: PASS

- [ ] **Step 5: Commit changes**

```bash
git add 004-work-opportunities/scripts/pipeline_analytics.py tests/test_pipeline_analytics.py
git commit -m "feat(pipeline): add conversion funnel analytics and metrics"
```

---

## Verification & Final Quality Gate

To confirm full system integrity after all tasks are completed:

1. **Unit & Integration Suite**:
   ```bash
   py -3.11 -m pytest tests/ -v
   ```
   *Expected:* All 79 original tests + new tests pass (approx. 90+ total tests passing).

2. **Full System Diagnostic**:
   ```bash
   python setup_vault.py --doctor
   ```
   *Expected:* All green checkmarks for Python, compilers, Obsidian CLI, and feed connectivity.

3. **Git Cleanliness**:
   ```bash
   git status
   ```
   *Expected:* Clean working tree, on branch `feat/ecosystem-integrations-roadmap`.
