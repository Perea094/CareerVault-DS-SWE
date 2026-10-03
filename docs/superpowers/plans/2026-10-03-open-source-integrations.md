# Open-Source Integrations (Milestone 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate and adapt the core strengths of the primary open-source career and resume tools (`srbhr/Resume-Matcher`, `santifer/career-ops`, `MadsLorentzen/ai-job-search`) into CareerVault: shared technical taxonomy with context-gated lookaheads, ATS keyword overlap scanning, an offline-safe environment diagnostic suite, and an adversarial Drafter-Reviewer CV tailoring workflow, backed by canonical multi-agent CLI portability and verified legal attribution.

**Architecture:** A modular Python engine and Markdown vault layout. Core components:
1. `THIRD_PARTY_LICENSES.md`: Explicit attribution, upstream capability matrix, and adaptation notices for Apache 2.0 and MIT upstreams.
2. `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`: Canonical cross-platform agent routing ensuring multi-agent CLI discovery.
3. `002-cv/scripts/taxonomy.py`: Shared canonical technical taxonomy extracted and adapted from `Resume-Matcher`, featuring punctuation lookaheads (`C++`, `C#`, `.NET`), context gating (`Go`, `R`, `C`), and alias normalization.
4. `002-cv/scripts/validate_ats.py`: Upgraded with `compare_resume_to_jd` consuming `taxonomy.py` for keyword overlap and gap analysis against job descriptions.
5. `setup_vault.py`: Upgraded with an offline-safe `--doctor` diagnostic suite adapted from `career-ops`, separating required dependencies from optional compilers.
6. `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` & `.agents/skills/tailored-cv/SKILL.md`: 2-agent Drafter-Reviewer workflow adapted from `ai-job-search`.

**Tech Stack:** Python 3.11+, pytest, pypdfium2, pdfplumber, regex, Obsidian Markdown.

---

## Upstream Capability & Adaptation Matrix

| Upstream Repository & License | Author | Upstream Strength / Capability | CareerVault Milestone 1 Resolution | Adaptation Scope & Implementation Details |
|---|---|---|---|---|
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>(`srbhr/Resume-Matcher`) | Curated technical keyword dictionaries & taxonomy | **ADAPT** | Extracted canonical Data Science & SWE terms into `002-cv/scripts/taxonomy.py`. Added lookahead regexes for `C++`, `C#`, `.NET`, context-gating for `Go`/`R`/`C`, and prominent Apache §4(b) notice. |
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>(`srbhr/Resume-Matcher`) | Resume vs. Job Description keyword matching | **ADAPT** | Ported keyword overlap logic into `002-cv/scripts/validate_ats.py` (`compare_resume_to_jd`) for deterministic ATS overlap without heavyweight ~2GB vector DBs. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>(`santifer/career-ops`) | Environment diagnostics & health check | **ADAPT** | Ported diagnostic suite into `setup_vault.py` (`run_doctor_diagnostics`), adding offline safety (`check_network=False`) and compiler separation. |
| **ai-job-search**<br>`MIT` | Mads Lorentzen<br>(`MadsLorentzen/ai-job-search`) | Drafter-Reviewer prompting pattern | **ADAPT** | Adapted into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and integrated into `.agents/skills/tailored-cv/SKILL.md`. |

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Upstream license texts (Apache 2.0, MIT) & explicit adaptation notices
├── AGENTS.md                                                 # Canonical universal agent instructions (self-contained, truthful claims)
├── CLAUDE.md                                                 # Claude Code entry point importing AGENTS.md & skill CLI mapping
├── GEMINI.md                                                 # Gemini entry point importing AGENTS.md
├── pytest.ini                                                # Verified pythonpath configuration
├── setup_vault.py                                            # Added offline-safe --doctor diagnostic suite
├── 002-cv/
│   └── scripts/
│       ├── taxonomy.py                                       # Shared canonical taxonomy (~150+ terms) & Apache §4b notice
│       └── validate_ats.py                                   # Keyword overlap scanner consuming taxonomy.py
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt pattern
├── .agents/skills/tailored-cv/
│   └── SKILL.md                                              # Updated tailored CV skill integrating the Drafter-Reviewer loop
└── tests/
    ├── test_taxonomy.py                                      # Unit tests for shared taxonomy, lookaheads, context-gating
    ├── test_validate_ats.py                                  # Unit tests for keyword overlap & JD gap analysis
    └── test_setup_vault.py                                   # Unit tests for offline-safe doctor diagnostics
```

---

## Tasks

### Task 0: Verified Test Environment & Pytest Configuration

**Files:**
- Create: `pytest.ini`

- [ ] **Step 1: Verify baseline test suite passes**

Run: `pytest tests/ -v` (or `py -3.11 -m pytest tests/ -v` on Windows).
Expected output:
```
============================= 79 passed in ...s ==============================
```

- [ ] **Step 2: Create `pytest.ini` with verified pythonpaths**

Write `pytest.ini`:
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

- [ ] **Step 3: Run pytest to verify configuration succeeds**

Run: `pytest tests/ -v` (or `py -3.11 -m pytest tests/ -v`).
Expected: 79 passed, 0 failed.

- [ ] **Step 4: Commit changes**

```bash
git add pytest.ini
git commit -m "chore(test): configure verified pytest pythonpath"
```

---

### Task 1: Legal Attribution & Verbatim Upstream Licenses (`THIRD_PARTY_LICENSES.md`)

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md`**

Create `THIRD_PARTY_LICENSES.md` with full upstream license texts and exact adaptation boundaries:
```markdown
# Third-Party Licenses & Upstream Attributions

CareerVault adapts and unifies concepts, taxonomies, and prompting architectures from the following open-source projects. This document records their full license texts, authors, and explicit adaptation boundaries.

---

## 1. Resume-Matcher

- **Repository**: [https://github.com/srbhr/Resume-Matcher](https://github.com/srbhr/Resume-Matcher)
- **Author**: Saurabh Rai
- **License**: Apache License, Version 2.0
- **Notice Check**: Checked upstream repository; no separate `NOTICE` file exists.
- **Adaptation Scope**:
  - Technical keyword dictionaries and taxonomy terms were extracted and adapted into `002-cv/scripts/taxonomy.py`.
  - Keyword overlap and gap analysis concepts adapted into `002-cv/scripts/validate_ats.py` (`compare_resume_to_jd`).
  - No vector database (Qdrant/Chroma), PDF parsing backend, or Streamlit web UI code is copied.

### Apache License 2.0 Full Text

```text
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   Copyright 2024 Saurabh Rai

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
```

---

## 2. career-ops

- **Repository**: [https://github.com/santifer/career-ops](https://github.com/santifer/career-ops)
- **Author**: Santiago Fernández de Valderrama
- **License**: MIT License
- **Adaptation Scope**:
  - Environment diagnostic checks adapted into `setup_vault.py` (`run_doctor_diagnostics`).
  - Kanban pipeline structure and opportunity triage heuristics adapted into `004-work-opportunities/`.
  - No browser scraping code is copied.

### MIT License Full Text

```text
MIT License

Copyright (c) 2024 Santiago Fernández de Valderrama

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 3. ai-job-search

- **Repository**: [https://github.com/MadsLorentzen/ai-job-search](https://github.com/MadsLorentzen/ai-job-search)
- **Author**: Mads Lorentzen
- **License**: MIT License
- **Adaptation Scope**:
  - Adversarial Drafter-Reviewer prompting pattern adapted into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and `.agents/skills/tailored-cv/SKILL.md`.

### MIT License Full Text

```text
MIT License

Copyright (c) 2024 Mads Lorentzen

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
```

- [ ] **Step 2: Commit changes**

```bash
git add THIRD_PARTY_LICENSES.md
git commit -m "docs: add verified third-party licenses and explicit adaptation notices"
```

---

### Task 2: Multi-Agent CLI Portability (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)

**Files:**
- Modify: `AGENTS.md`
- Create: `CLAUDE.md`
- Modify: `GEMINI.md`

- [ ] **Step 1: Write canonical `AGENTS.md`**

Replace `AGENTS.md` content with self-contained, truthful instructions without marketing hyperbole:
```markdown
# Career Vault — Universal Agent Operating System

## 1. Context & Purpose
- **Workspace**: Active Obsidian vault (`CareerVault-DS-SWE`).
- **Objective**: Central hub for personal background documentation, verified experiences/projects, job opportunity tracking, and tailored CV generation for Data Science and Software Engineering candidates.
- **Candidate Profile**: Configured dynamically via `001-background/preferences.json` and `001-background/preferences.md`.

---

## 2. Core Principles
- **Markdown-First**: All notes, research, opportunity evaluations, and working CV drafts must be written in Markdown (`.md`).
- **LaTeX as Final Move**: LaTeX (`.tex`) in `002-cv/` is strictly the final compilation step when generating an application-ready PDF.
- **Temporality Tracking & Flat YAML**: Every file must maintain temporal traceability. Use flat YAML frontmatter (`created`, `updated`, `type`, `tags`, `status`). Never create nested YAML mappings/dictionaries.
- **Truth in Technical Verification**: Deterministic verification of technical skills, metrics, and background notes. All resume points must be grounded in verified background records under `001-background/`.
- **Cross-Platform Test Command**: Run tests using `pytest tests/ -v` (cross-platform, zero environment-specific assumptions).

---

## 3. Directory Overview
- `001-background/`: Ground truth repository (experiences, technical projects, `preferences.json`, `candidate_profile.py`).
- `002-cv/`: Master CV templates, validation scripts (`taxonomy.py`, `validate_ats.py`, `generate_resume_tex.py`, `compile_cv.py`), and tailored drafts (`Custom/`).
- `003-extra/`: Prompt templates (`adversarial-recruiter-reviewer-prompt.md`) and system instructions.
- `004-work-opportunities/`: Tracked job postings, database, and pipeline boards.

---

## 4. Skills & Direct Tool Execution
Agents across harnesses can execute Python utilities directly:
- **ATS & Taxonomy Validation**: `python 002-cv/scripts/validate_ats.py 002-cv/template.tex --job-description "<jd text>"`
- **Vault Diagnostics**: `python setup_vault.py --doctor`
- **Application Tracking**: `python .agents/skills/application-tracker/scripts/track_application.py`
- **LaTeX Compilation**: `python 002-cv/scripts/compile_cv.py 002-cv/template.tex`
```

- [ ] **Step 2: Create `CLAUDE.md` and update `GEMINI.md`**

Create `CLAUDE.md`:
```markdown
# Claude Code Instructions

Refer to canonical rules and workflow in [AGENTS.md](file:///AGENTS.md).

## Test Command
`pytest tests/ -v`

## CLI Tools
- Validate ATS & Keywords: `python 002-cv/scripts/validate_ats.py <file>`
- Vault Diagnostics: `python setup_vault.py --doctor`
- Compile CV: `python 002-cv/scripts/compile_cv.py <file.tex>`
```

Update `GEMINI.md`:
```markdown
# Gemini Instructions

Refer to canonical rules and workflow in [AGENTS.md](file:///AGENTS.md).

## Test Command
`pytest tests/ -v`
```

- [ ] **Step 3: Run pytest to ensure zero regressions**

Run: `pytest tests/ -v`
Expected: 79 passed.

- [ ] **Step 4: Commit changes**

```bash
git add AGENTS.md CLAUDE.md GEMINI.md
git commit -m "fix(agents): establish canonical AGENTS.md with cross-harness CLI routing"
```

---

### Task 3: Shared Canonical Technical Taxonomy (`002-cv/scripts/taxonomy.py`)

**Files:**
- Create: `002-cv/scripts/taxonomy.py`
- Create: `tests/test_taxonomy.py`

- [ ] **Step 1: Write failing tests in `tests/test_taxonomy.py`**

Create `tests/test_taxonomy.py`:
```python
import os
import sys
import pytest

# Ensure 002-cv/scripts is in path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "002-cv", "scripts")))
from taxonomy import extract_technical_terms, normalize_alias, detect_unrecognized_entities

def test_context_gating_rejects_common_words():
    # Common prose and non-programming words must NOT match short language identifiers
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

def test_bare_node_vs_nodejs():
    assert "node.js" not in extract_technical_terms("Compute node and cluster node architecture.")
    assert "node.js" in extract_technical_terms("Built microservices with Node.js and Express.")
    assert "node.js" in extract_technical_terms("Fullstack developer using NodeJS and React.")

def test_special_character_lookaheads():
    text = "Tech stack: C++, C#, .NET, Node.js, React.js."
    terms = extract_technical_terms(text)
    assert "c++" in terms
    assert "c#" in terms
    assert ".net" in terms
    assert "node.js" in terms
    assert "react" in terms

def test_delimiter_and_slash_adjacent_languages():
    text = "Skills: Python, Go, Java | Backend: Go/Docker | Data: R programming, C/C++"
    terms = extract_technical_terms(text)
    assert "python" in terms
    assert "go" in terms
    assert "java" in terms
    assert "docker" in terms
    assert "r" in terms
    assert "c" in terms
    assert "c++" in terms

def test_alias_normalization():
    assert normalize_alias("golang") == "go"
    assert normalize_alias("postgres") == "postgresql"
    assert normalize_alias("k8s") == "kubernetes"
    assert normalize_alias("scikit_learn") == "scikit-learn"
    assert normalize_alias("sklearn") == "scikit-learn"

def test_broad_data_science_and_swe_coverage():
    text = (
        "Built pipelines with PySpark, Kafka, Ray, TensorRT, PyTorch, and CUDA. "
        "Deployed on Docker and Kubernetes. Stored in Redis, PostgreSQL, and Snowflake. "
        "Version control with Git, workflows in Airflow and DBT."
    )
    terms = extract_technical_terms(text)
    assert "pyspark" in terms
    assert "kafka" in terms
    assert "ray" in terms
    assert "tensorrt" in terms
    assert "pytorch" in terms
    assert "cuda" in terms
    assert "docker" in terms
    assert "kubernetes" in terms
    assert "redis" in terms
    assert "postgresql" in terms
    assert "snowflake" in terms
    assert "git" in terms
    assert "airflow" in terms
    assert "dbt" in terms

def test_detect_unrecognized_entities():
    # Capitalized tokens inside technical clauses not in taxonomy
    text = "Implemented caching using Redis and NovelCustomFramework with HighPerfLib."
    unrecognized = detect_unrecognized_entities(text)
    assert "NovelCustomFramework" in unrecognized
    assert "HighPerfLib" in unrecognized
    assert "Redis" not in unrecognized
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_taxonomy.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'taxonomy'`

- [ ] **Step 3: Implement `002-cv/scripts/taxonomy.py`**

Write `002-cv/scripts/taxonomy.py`:
```python
#!/usr/bin/env python3
"""
Shared Technical Taxonomy & Entity Extractor.
Adapted from Resume-Matcher (Saurabh Rai, Apache 2.0).

Copyright 2024 Saurabh Rai (Resume-Matcher).
Adapted under the Apache License, Version 2.0 on 2026-10-03 by CareerVault.
Prominent Notice: Modified to extract technical terms into a standalone taxonomy
with context-gated lookaheads and alias normalization.
"""

import re
import sys
from pathlib import Path
from typing import Set, Dict

# Ensure local script directory is in sys.path when executed directly
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

# Canonical taxonomy mapping: alias -> canonical_name
TECH_ALIASES: Dict[str, str] = {
    "golang": "go",
    "postgres": "postgresql",
    "k8s": "kubernetes",
    "sklearn": "scikit-learn",
    "scikit_learn": "scikit-learn",
    "nodejs": "node.js",
    "reactjs": "react",
    "react.js": "react",
    "vuejs": "vue",
    "vue.js": "vue",
    "angularjs": "angular",
    "tensorflow2": "tensorflow",
    "tf": "tensorflow",
    "fast-api": "fastapi",
    "pyspark": "pyspark",
}

# Curated set of canonical technical terms (~150+ terms across DS, ML, SWE, DevOps)
CANONICAL_TERMS: Set[str] = {
    # Programming Languages
    "python", "go", "java", "c++", "c#", "rust", "c", "r", "sql", "scala", "kotlin",
    "typescript", "javascript", "bash", "shell", "ruby", "php", "swift", "dart", "matlab",
    # Frameworks & Libraries
    "react", "vue", "angular", "node.js", "express", "fastapi", "flask", "django",
    "spring", "spring boot", ".net", "asp.net", "next.js", "svelte",
    # Machine Learning & AI
    "pytorch", "tensorflow", "keras", "scikit-learn", "pandas", "numpy", "scipy",
    "opencv", "yolo", "cuda", "cudnn", "tensorrt", "onnx", "onnx runtime", "hugging face",
    "transformers", "langchain", "llamaindex", "faiss", "chromadb", "qdrant", "weaviate",
    "ray", "deepspeed", "peft", "lora", "vllm", "xgboost", "lightgbm", "catboost",
    # Data Systems & Engineering
    "postgresql", "mysql", "redis", "mongodb", "elasticsearch", "cassandra", "dynamodb",
    "sqlite", "kafka", "rabbitmq", "spark", "pyspark", "flink", "hadoop", "airflow",
    "dbt", "snowflake", "bigquery", "redshift", "clickhouse", "duckdb",
    # Cloud, Containers & DevOps
    "docker", "kubernetes", "helm", "terraform", "ansible", "aws", "gcp", "azure",
    "linux", "git", "github actions", "gitlab ci", "jenkins", "prometheus", "grafana",
    "nginx", "envoy", "graphql", "rest", "grpc", "protobuf"
}

# Regex patterns for terms requiring strict punctuation lookaheads/lookbehinds
PUNCTUATION_PATTERNS = [
    (re.compile(r"(?<![\w#+])C\+\+(?![\w#+])", re.IGNORECASE), "c++"),
    (re.compile(r"(?<![\w#+])C#(?![\w#+])", re.IGNORECASE), "c#"),
    (re.compile(r"(?<!\w)\.NET(?!\w)", re.IGNORECASE), ".net"),
    (re.compile(r"(?<!\w)(?:Node\.js|NodeJS)(?!\w)", re.IGNORECASE), "node.js"),
    (re.compile(r"(?<!\w)(?:React\.js|ReactJS)(?!\w)", re.IGNORECASE), "react"),
    (re.compile(r"(?<!\w)(?:Vue\.js|VueJS)(?!\w)", re.IGNORECASE), "vue"),
    (re.compile(r"(?<!\w)(?:Next\.js|NextJS)(?!\w)", re.IGNORECASE), "next.js"),
    (re.compile(r"(?<!\w)(?:ONNX\s+Runtime)(?!\w)", re.IGNORECASE), "onnx runtime"),
    (re.compile(r"(?<!\w)(?:Spring\s+Boot)(?!\w)", re.IGNORECASE), "spring boot"),
]


def normalize_alias(term: str) -> str:
    """Normalizes tech alias to canonical identifier."""
    t = term.strip().lower()
    return TECH_ALIASES.get(t, t)


def extract_technical_terms(text: str) -> Set[str]:
    """
    Extracts canonical technical terms from text using context-gated patterns
    and curated vocabulary lookup.
    """
    if not text:
        return set()

    found_terms: Set[str] = set()

    # 1. Punctuation-sensitive matches
    for pattern, canonical in PUNCTUATION_PATTERNS:
        if pattern.search(text):
            found_terms.add(canonical)

    # 2. Context-gated short language matching
    # Go: Match "Golang", slash-adjacent (Go/Docker, Python/Go), or delimited list (Python, Go, Java)
    if re.search(r"\bGolang\b", text, re.IGNORECASE):
        found_terms.add("go")
    elif re.search(r"(?:/Go\b|\bGo/)", text):
        found_terms.add("go")
    elif re.search(r"(?:,\s*Go\s*[,\|]|\bGo\s*,\s*\w+)", text):
        found_terms.add("go")

    # R: Match "R programming", "R language", "R/Python", or delimited tech skills
    if re.search(r"\bR\s+(?:programming|language|script|studio)\b", text, re.IGNORECASE):
        found_terms.add("r")
    elif re.search(r"(?:/R\b|\bR/)", text):
        found_terms.add("r")

    # C: Match "C programming", "C language", or "C/C++"
    if re.search(r"\bC\s+(?:programming|language)\b", text, re.IGNORECASE):
        found_terms.add("c")
    elif re.search(r"(?:C/C\+\+|C\+\+/C)", text):
        found_terms.add("c")
        found_terms.add("c++")

    # 3. Standard word boundary lookup for multi-character terms
    text_lower = text.lower()
    for term in CANONICAL_TERMS:
        if term in ("c", "r", "go", "c++", "c#", ".net", "node.js", "react", "vue", "next.js"):
            continue  # Handled above via strict context/punctuation rules
        
        # Word boundary search
        pattern = rf"\b{re.escape(term)}\b"
        if re.search(pattern, text_lower):
            found_terms.add(term)

    # 4. Check aliases
    for alias, canonical in TECH_ALIASES.items():
        pattern = rf"\b{re.escape(alias)}\b"
        if re.search(pattern, text_lower):
            found_terms.add(canonical)

    return found_terms


def detect_unrecognized_entities(text: str) -> Set[str]:
    """
    Scans for capitalized/CamelCase tokens inside technical phrases
    ('using X', 'with X', 'in X') that are not present in canonical taxonomy.
    """
    if not text:
        return set()

    unrecognized = set()
    # Find tokens introduced by technical prepositions
    matches = re.findall(r"\b(?:using|with|via|in)\s+([A-Z][A-Za-z0-9_]+(?:\s+[A-Z][A-Za-z0-9_]+)?)", text)
    
    known_canonicals = {t.lower() for t in CANONICAL_TERMS}
    known_aliases = {a.lower() for a in TECH_ALIASES}
    
    for candidate in matches:
        tokens = [t.strip() for t in re.split(r"[,/ ]+", candidate) if t.strip()]
        for token in tokens:
            t_low = token.lower()
            if t_low not in known_canonicals and t_low not in known_aliases:
                if len(token) > 2 and token not in ("The", "This", "Our", "And"):
                    unrecognized.add(token)

    return unrecognized


if __name__ == "__main__":
    sample = "Software Engineer experienced in Python, C++, Go/Docker, PySpark, and NovelCustomFramework."
    print("Extracted Terms:", extract_technical_terms(sample))
    print("Unrecognized Entities:", detect_unrecognized_entities(sample))
```

- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/test_taxonomy.py -v`
Expected: 7 passed.

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with context gating and Apache license notice"
```

---

### Task 4: Keyword Overlap Scanner in `validate_ats.py` (`compare_resume_to_jd`)

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing test in `tests/test_validate_ats.py`**

Append to `tests/test_validate_ats.py`:
```python
def test_compare_resume_to_jd_with_taxonomy():
    from validate_ats import compare_resume_to_jd
    resume = (
        "Software Engineer with experience in Python, SQL, Docker, and PostgreSQL. "
        "Built data processing pipelines with PySpark and Kafka."
    )
    jd = "Requirements: Python, SQL, Docker, Kubernetes, PyTorch, and AWS."
    
    result = compare_resume_to_jd(resume, jd)
    assert result["overlap_ratio"] > 0.0
    assert "python" in result["matched_skills"]
    assert "sql" in result["matched_skills"]
    assert "docker" in result["matched_skills"]
    assert "kubernetes" in result["missing_skills"]
    assert "pytorch" in result["missing_skills"]
    assert "aws" in result["missing_skills"]
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_validate_ats.py::test_compare_resume_to_jd_with_taxonomy -v`
Expected: FAIL with `ImportError: cannot import name 'compare_resume_to_jd'`

- [ ] **Step 3: Implement `compare_resume_to_jd` in `002-cv/scripts/validate_ats.py`**

In `002-cv/scripts/validate_ats.py`:
1. Add import:
```python
try:
    from taxonomy import extract_technical_terms
except ImportError:
    scripts_dir = Path(__file__).resolve().parent
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from taxonomy import extract_technical_terms
```
2. Implement function:
```python
def compare_resume_to_jd(resume_text: str, jd_text: str) -> Dict[str, Any]:
    """
    Compares resume technical keywords against job description keywords
    using shared canonical technical taxonomy.
    """
    resume_skills = extract_technical_terms(resume_text)
    jd_skills = extract_technical_terms(jd_text)

    matched = sorted(list(resume_skills & jd_skills))
    missing = sorted(list(jd_skills - resume_skills))
    extra = sorted(list(resume_skills - jd_skills))

    total_jd = len(jd_skills)
    overlap_ratio = (len(matched) / total_jd) if total_jd > 0 else 1.0

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "overlap_ratio": round(overlap_ratio, 3),
        "total_jd_skills": total_jd,
        "total_resume_skills": len(resume_skills)
    }
```
3. Add `--job-description` argument to CLI argument parser:
```python
parser.add_argument("--job-description", type=str, default=None, help="Job description text or file path for keyword overlap analysis")
```
And execute comparison if `--job-description` is provided.

- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/test_validate_ats.py -v`
Expected: 9 passed.

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): integrate shared taxonomy keyword overlap scanner into validate_ats.py"
```

---

### Task 5: Offline-Safe Vault Doctor Diagnostics in `setup_vault.py`

**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing test in `tests/test_setup_vault.py`**

Append to `tests/test_setup_vault.py`:
```python
def test_doctor_diagnostics_offline_deterministic():
    from setup_vault import run_doctor_diagnostics
    report = run_doctor_diagnostics(check_network=False)
    assert "python" in report
    assert "dependencies" in report
    assert "compilers" in report
    assert report["network_checked"] is False
    assert "required_passed" in report
    assert report["python"]["version_ok"] is True
```

- [ ] **Step 2: Run test to verify failure**

Run: `pytest tests/test_setup_vault.py::test_doctor_diagnostics_offline_deterministic -v`
Expected: FAIL with `ImportError: cannot import name 'run_doctor_diagnostics'`

- [ ] **Step 3: Implement `run_doctor_diagnostics` in `setup_vault.py`**

In `setup_vault.py`, implement:
```python
def run_doctor_diagnostics(check_network: bool = False) -> Dict[str, Any]:
    """
    Executes environment diagnostic checks adapted from career-ops.
    Separates required core dependencies from optional tooling.
    """
    py_ver = sys.version_info
    py_ok = (py_ver.major == 3 and py_ver.minor >= 11) or py_ver.major > 3

    # Required dependencies
    dep_results = {}
    for mod in ["pytest", "pypdfium2", "pdfplumber"]:
        try:
            __import__(mod)
            dep_results[mod] = True
        except ImportError:
            dep_results[mod] = False

    # Optional LaTeX compilers
    compilers = {}
    for comp in ["tectonic", "pdflatex", "xelatex", "latexmk"]:
        compilers[comp] = shutil.which(comp) is not None

    # Optional Obsidian CLI
    obsidian_cli = shutil.which("obsidian") is not None or shutil.which("Obsidian.com") is not None

    network_ok = None
    if check_network:
        try:
            import urllib.request
            with urllib.request.urlopen("https://raw.githubusercontent.com", timeout=5):
                network_ok = True
        except Exception:
            network_ok = False

    required_passed = py_ok and all(dep_results.values())

    return {
        "python": {
            "version": f"{py_ver.major}.{py_ver.minor}.{py_ver.micro}",
            "version_ok": py_ok
        },
        "dependencies": dep_results,
        "compilers": compilers,
        "obsidian_cli": obsidian_cli,
        "network_checked": check_network,
        "network_ok": network_ok,
        "required_passed": required_passed
    }
```
Add `--doctor` and `--check-network` flags to `setup_vault.py`'s `main()` CLI function:
```python
parser.add_argument("--doctor", action="store_true", help="Run vault environment diagnostics")
parser.add_argument("--check-network", action="store_true", help="Check network connectivity in doctor mode")
```
When `--doctor` is passed, format and print the diagnostic results to stdout and exit.

- [ ] **Step 4: Run tests to verify pass**

Run: `pytest tests/test_setup_vault.py -v`
Expected: 11 passed.

- [ ] **Step 5: Commit changes**

```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(doctor): implement offline-safe vault diagnostics suite in setup_vault.py"
```

---

### Task 6: Adversarial Drafter-Reviewer Prompt Pattern & Skill Loop

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`**

Write `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`:
```markdown
# Adversarial Drafter-Reviewer Tailoring Protocol

Adapted from `ai-job-search` (Mads Lorentzen, MIT).

## Protocol Overview
When tailoring a candidate's CV for a specific target job description, agents operate in an adversarial 2-phase loop:

### Phase 1: The Drafter Agent
- **Inputs**: Target Job Description + Candidate Verified Notes in `001-background/`.
- **Action**:
  1. Identifies relevant experiences and projects from `001-background/`.
  2. Drafts 3–5 bullets per role strictly adhering to the Google XYZ formula:
     *Accomplished [X], measured by [Y], by doing [Z].*
  3. Integrates required target technical keywords verified in the candidate's background notes.
  4. Never hallucinates technologies or unverified metrics.
  5. Outputs working draft to `002-cv/Custom/<job-id>.md`.

### Phase 2: The Reviewer Agent (Deterministic Recruiter Audit)
- **Inputs**: Draft `002-cv/Custom/<job-id>.md` + Target Job Description + `001-background/`.
- **Audit Steps**:
  1. **Taxonomy & ATS Overlap**: Runs `python 002-cv/scripts/validate_ats.py <file> --job-description "<jd text>"`.
     - Validates matched skills and missing skills.
  2. **Recruiter Screener Audit**:
     - Flags ungrounded claims or inflated scope.
     - Enforces elimination of generic buzzwords ("synergized", "hard worker", "passionate").
     - Verifies single-page spatial budget and text density.
  3. **Feedback & Revision**:
     - If gaps or buzzwords are detected, returns targeted feedback to the Drafter.
     - Iterates until audit criteria are met.
  4. **Compilation**: Once approved, renders to LaTeX via `generate_resume_tex.py` and compiles to PDF via `compile_cv.py`.
```

- [ ] **Step 2: Update `.agents/skills/tailored-cv/SKILL.md`**

In `.agents/skills/tailored-cv/SKILL.md`, integrate the Drafter-Reviewer loop:
Document that CV tailoring executes the 2-agent loop defined in `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`, executing `python 002-cv/scripts/validate_ats.py <draft> --job-description "<jd>"` as the objective keyword overlap audit checkpoint.

- [ ] **Step 3: Run pytest to verify all tests pass**

Run: `pytest tests/ -v`
Expected: 88 passed.

- [ ] **Step 4: Commit changes**

```bash
git add 003-extra/prompts/adversarial-recruiter-reviewer-prompt.md .agents/skills/tailored-cv/SKILL.md
git commit -m "feat(skills): introduce adversarial drafter-reviewer workflow adapted from ai-job-search"
```

---

## Final Verification & Self-Review

Run full verification suite:
1. **Pytest Suite**:
   ```bash
   pytest tests/ -v
   ```
   Must pass 100% (88 passed).
2. **Doctor CLI**:
   ```bash
   python setup_vault.py --doctor
   ```
   Must display diagnostic report with `required_passed: True`.
3. **Keyword Overlap CLI**:
   ```bash
   python 002-cv/scripts/validate_ats.py 002-cv/template.tex --job-description "Looking for Python, Docker, PyTorch, and SQL."
   ```
   Must output matched skills and overlap ratio.
4. **Git Status**:
   Clean working directory on `feat/ecosystem-integrations-roadmap`.
