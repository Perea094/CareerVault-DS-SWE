---
name: tailored-cv
description: Use when adapting the candidate's CV for a specific job posting, internship application, or clustering multiple opportunities into archetype resumes.
---

# tailored-cv

Adapts the master CV template (`002-cv/template.tex`) and verified background assets (`001-background/`) into targeted, ATS-optimized 1-page resumes for specific roles or clustered opportunity archetypes using the adversarial Drafter-Reviewer workflow.

---

## When to Use

- **1-to-1 Tailoring**: High-priority or specialized applications.
- **Archetype Clustering**: Batches of opportunities (3+ roles) sharing similar technical requirements.
- Translating approved Markdown CV drafts into compilation-ready LaTeX (`002-cv/Custom/*.tex`).

**Do NOT use for**: Ingesting raw experiences (use [add-experience-curriculum](../add-experience-curriculum/SKILL.md)), scraping job feeds (use [opportunity-scout](../opportunity-scout/SKILL.md)), or inventing unevidenced skills.

---

## Adversarial Drafter-Reviewer Architecture

Tailoring follows the adversarial drafter-reviewer protocol detailed in [adversarial-recruiter-reviewer-prompt.md](../../../003-extra/prompts/adversarial-recruiter-reviewer-prompt.md).

### Subagent Context Isolation
The Drafter and Reviewer MUST execute as **distinct subagents** (e.g., dispatched via `invoke_subagent` or executed in separate CLI agent processes). The Reviewer agent receives strictly:
1. Candidate verified notes in `001-background/`.
2. Target job description file in `004-work-opportunities/`.
3. Draft resume in `002-cv/Custom/<id>.md`.

The Reviewer shares zero conversational context, prompt history, or working memory with the Drafter to eliminate confirmation bias.

### Deterministic Recruiter Verification CLI
The Reviewer executes deterministic validation via the command line:
```bash
python 002-cv/scripts/validate_ats.py 002-cv/Custom/<id>.md --jd-file <target_jd_path> --background-dir 001-background/ --json
```

### Deterministic Verification Gates
1. **Grounding Subset Gate**:
   - Asserts $\text{Skills}_{\text{draft}} \subseteq \text{Skills}_{\text{background}}$.
   - If `grounding.is_grounded is False`, the Reviewer **rejects** the draft immediately with the ungrounded skills list.
2. **Signal & Overlap Gate**:
   - If `keyword_overlap.status == "insufficient_jd_signal"`: The audit **FAILS** (insufficient JD technical signal). The Reviewer halts and requests a valid technical JD.
   - Target achievable overlap threshold: `achievable_overlap_ratio >= 0.70` (must cover at least 70% of JD skills that are documented in candidate background).
3. **Pre-Approval Single-Page Spatial Budget Gate**:
   - `word_count <= 550` and `is_single_page is True` on the Markdown draft *before* any LaTeX compilation.
4. **Iteration Cap & Exit**:
   - Max 3 iterations. If any gate fails and iteration count $< 3$, return structured defects to Drafter for revision.
   - If iteration count $= 3$, **HALT** and generate an Escalation Report detailing exact ungrounded claims or missing keywords for human candidate review.
   - Once all gates pass: **APPROVED**. Format into LaTeX (`002-cv/template.tex`) and compile via `python 002-cv/scripts/compile_cv.py`.

---

## Execution Modes

### Mode 1: 1-to-1 Dedicated CV (Single Role)

1. **Deconstruct JD**: Extract core languages, frameworks, domain requirements, and constraints from [preferences.md](../../../001-background/preferences.md).
2. **Relevance Selection**: Prioritize the top 3 projects from [001-background/](../../../001-background/) matching the domain:
   - *Edge AI / Vision / Robotics*: Computer vision models, embedded inference, real-time pipelines.
   - *RL / Systems / Performance*: Deep reinforcement learning agents, distributed architectures.
   - *Data / Lakehouse / SQL*: Distributed pipelines, ETL/ELT, Lakehouse architectures.
   - *GenAI / Agents / LLMs*: Fine-tuning, RAG, tool calling, agent workflows.
3. **Draft Markdown (`002-cv/Custom/YYYY-MM-DD-<company>-<role>.md`)**:
   - Apply Google XYZ format (*Accomplished [X], measured by [Y], by doing [Z]*).
   - Reorder `Technical Skills` and `Coursework` to prioritize the JD's keywords.
   - Enforce strict 1-page density (max 3 experiences, 3 projects, word count $\le 550$).
4. **Adversarial Review**: Run Reviewer subagent using `python 002-cv/scripts/validate_ats.py <draft> --jd-file <jd_path> --background-dir 001-background/ --json`.
5. **LaTeX Compilation (Final Move)**: When approved, compile into `002-cv/Custom/YYYY-MM-DD-<company>-<role>.tex` using `002-cv/template.tex` via `compile_cv.py`.

### Mode 2: Clustered Archetype CVs (Batch Roles)

1. **Stack Intersection**: Group input opportunities into core technical archetypes:
   - **Edge AI & Vision**: C++, Linux/RTOS, Edge NPUs, OpenCV.
   - **AI & Agentic Systems**: Python, RAG, LLM fine-tuning, APIs.
   - **Data Platform & Analytics**: Distributed SQL, dbt, PySpark, Lakehouse pipelines.
   - **RL & Systems Research**: PyTorch, distributed systems, stochastic optimization, C++.
2. **Generate Archetype CV**: Create `002-cv/Custom/YYYY-MM-DD-archetype-<name>.md` for each active cluster.
3. **Adversarial Audit**: Review archetype draft against target cluster listings using `validate_ats.py`.
4. **Distribution Matrix**: Output a concise markdown table mapping each job opening to its corresponding tailored CV file.

---

## Frontmatter & Obsidian Invariants

All Markdown CV drafts in `002-cv/Custom/` must use flat properties and alphanumeric tags:

```yaml
---
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: custom-cv
mode: single-role # or "archetype"
target: "Company - Role" # or "Archetype Name"
status: draft # or "approved", "applied"
tags: [cv, custom-cv, summer-2027, <slug>] # Alphanumeric only: NEVER pure numbers like 2027
candidate: "Candidate Name"
candidate_profile_ref: "001-background/preferences.md"
---
```

---

## Strict Guardrails

- **Deterministic Mechanical Verification**: Every metric, tool, and claim MUST originate from [001-background/](../../../001-background/). All draft technical skills are deterministically verified via `validate_ats.py` against `001-background/` ground truth records (rejecting unsubstantiated "zero hallucination" claims).
- **1-Page Discipline**: Strict single-page spatial budget ($\le 550$ words) enforced in Markdown prior to LaTeX compilation.
- **Obsidian Safety**: Flat properties only (no nested YAML maps); tags must contain letters to prevent Obsidian `⚠️` warnings.
- **Iteration Cap**: Maximum of 3 drafter-reviewer cycles before escalation to the human candidate.
