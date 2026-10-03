# Career Vault — Universal Agent Operating System

## 1. Context & Purpose
- **Workspace**: Active Obsidian vault (`CareerVault-DS-SWE`).
- **Objective**: Central hub for personal background documentation, verified experiences/projects, job opportunity tracking, and tailored CV generation for Data Science and Software Engineering candidates.
- **Candidate Profile**: Configured dynamically via `001-background/preferences.json` and `001-background/preferences.md`.

---

## 2. Core Principles
- **Markdown-First**: All notes, research, opportunity evaluations, and working CV drafts must be written in Markdown (`.md`).
- **LaTeX as Final Move**: LaTeX (`.tex`) in `002-cv/` is strictly the final compilation step when generating an application-ready PDF.
- **Temporality Tracking & Flat YAML**: Every file must maintain temporal traceability—either in its filename (e.g., `YYYY-MM-DD`) or inside its YAML frontmatter (`created`, `updated`, `type`, `tags`, `status`). Never create nested YAML mappings/dictionaries.
  - *Obsidian Property Compatibility*: Obsidian only supports flat properties. Never create nested YAML mappings/dictionaries.
  - *Obsidian Tag Rules*: All tags must contain non-numerical characters (e.g., use `summer-2027`, never pure numbers like `2027`).
- **Deterministic Verification**: CareerVault uses deterministic mechanical verification for technical skills, metrics, and background notes. All resume points must be grounded in verified background records under `001-background/`. We reject unsubstantiated "zero hallucination" claims.
- **Cross-Platform Test Command**: Run tests using `py -3.11 -m pytest tests/ -v` or `pytest tests/ -v`.

---

## 3. Directory Overview
- `001-background/`: Ground truth repository (experiences, technical projects, `preferences.json`, and `preferences.md`).
- `002-cv/`: Master CV templates, validation scripts (`taxonomy.py`, `validate_ats.py`, `generate_resume_tex.py`, `compile_cv.py`), and tailored drafts (`Custom/`).
- `003-extra/`: Prompt templates (`adversarial-recruiter-reviewer-prompt.md`) and system instructions.
- `004-work-opportunities/`: Tracked job postings, database, and pipeline boards.

---

## 4. Flexible Workflows

### Workflow 0: Onboarding & Kickoff ("Hi, I already ran the setup script, what is the next step?")
When the candidate initiates the session with this kickoff prompt:
1. Inspect `001-background/preferences.json` and `001-background/preferences.md` to confirm the configured profile, target domains, and availability.
2. Verify that the starter LaTeX resume exists in `002-cv/` and run `python 002-cv/scripts/validate_ats.py 002-cv/template.tex` to confirm the baseline ATS score.
3. Present the candidate with the 3 immediate actionable next steps:
   - **Path A: Ingest Verified Background**: Add past projects, GitHub repositories, or internships to `001-background/` using `add-experience-curriculum`.
   - **Path B: Scout Global Tech Opportunities**: Run `opportunity-scout` to search 19 tech feeds and evaluate listings against their active constraints.
   - **Path C: Tailor for a Target Role**: If they have a specific job description ready, immediately draft a tailored 1-page CV using `tailored-cv`.

### Workflow 1: Opportunity Intake & Triage
1. Save the job description in Markdown under `004-work-opportunities/` with flat YAML frontmatter tracking temporality and metadata (`date`, `company`, `role`, `status`, `tags`). Store raw JD under `## Job Description` and evaluations under `## Candidate Evaluation`.
2. Review the role against the active criteria in `001-background/preferences.md`.
3. File the opportunity into the appropriate folder (e.g., eligible vs. non-eligible) and append a concise evaluation note highlighting relevant matches and gaps.

### Workflow 2: Tailoring CVs (Powered by Drafter-Reviewer)
1. Drafter identifies relevant background in `001-background/` and drafts `002-cv/Custom/<id>.md`.
2. Reviewer (invoked in an isolated subagent) runs ATS & keyword overlap audit: `python 002-cv/scripts/validate_ats.py <draft> --jd-file <jd_file> --background-dir 001-background/`.
3. Verifies skills subset: all draft technical skills must exist in `001-background/`.
4. Enforces single-page budget ($\le 550$ words) and max 3 iterations. Once approved, format into LaTeX using `002-cv/template.tex` and compile via `compile_cv.py`.

### Workflow 3: Background Maintenance
- When new projects, coursework, or achievements occur, document them in `001-background/` first so they are immediately available for future CV tailoring.

---

## 5. Obsidian CLI Guidelines & Universality
- **Optional Accelerator**: The official `obsidian` CLI command (`Obsidian.com`) is an optional tool for vaults open in the Obsidian desktop application. When available, use it for convenient indexed actions:
  - **Search**: `obsidian search query="..."` or `obsidian search:context query="..."`
  - **Metadata**: `obsidian property:read` / `obsidian property:set`
  - **Tasks**: `obsidian tasks todo verbose` / `obsidian task done ref="..."`
  - **Tags**: `obsidian tags counts`
- **Native File-System Fallback**: If `obsidian` is not installed or not in `PATH`, agents operate 100% autonomously using standard file tools (`view_file`, `write_to_file`, `replace_file_content`, and grep). All vault skills and formats are completely Markdown-native and independent of Obsidian.

---

## 6. Direct Skill Tool Invocations Across Agent Harnesses
Agents across harnesses execute Python utilities directly:
- **tailored-cv**: `python 002-cv/scripts/validate_ats.py <resume> --jd-file <jd_path> --background-dir 001-background/`
- **vault-doctor**: `python setup_vault.py --doctor`
- **compile-cv**: `python 002-cv/scripts/compile_cv.py <file.tex>`
