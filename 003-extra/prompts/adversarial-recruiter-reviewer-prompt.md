# Adversarial Drafter-Reviewer Tailoring Protocol

Adapted from `ai-job-search` (Mads Lorentzen, MIT) with deterministic verification gates.

## Subagent Context Isolation Invariant
The Drafter and Reviewer MUST execute as **distinct subagents** (e.g., dispatched via `invoke_subagent` or executed in separate CLI agent processes). The Reviewer agent receives only:
1. Candidate verified notes in `001-background/`.
2. Target job description file in `004-work-opportunities/`.
3. Draft resume in `002-cv/Custom/<id>.md`.
The Reviewer shares zero conversational context, prompt history, or working memory with the Drafter.

---

## Phase 1: The Drafter Subagent
- **Inputs**: Target Job Description File (`004-work-opportunities/<id>.md`) + Candidate Verified Notes in `001-background/`.
- **Action**:
  1. Identifies relevant experiences and projects from `001-background/`.
  2. Drafts 3–5 bullets per role strictly adhering to the Google XYZ formula:
     *Accomplished [X], measured by [Y], by doing [Z].*
  3. Integrates required technical keywords that are legitimately documented in `001-background/`.
  4. Keeps word count under 550 words to guarantee single-page geometry.
  5. Outputs draft to `002-cv/Custom/<id>.md`.

---

## Phase 2: The Reviewer Subagent (Deterministic Recruiter Gate)
- **Inputs**: Draft `002-cv/Custom/<id>.md` + Target JD file + `001-background/`.
- **Deterministic Gates (Executed via CLI)**:
  Run:
  `python 002-cv/scripts/validate_ats.py 002-cv/Custom/<id>.md --jd-file <target_jd_path> --background-dir 001-background/`

  1. **Grounding Subset Gate**:
     Asserts $\text{Skills}_{\text{draft}} \subseteq \text{Skills}_{\text{background}}$.
     If `grounding.is_grounded is False`, the Reviewer **rejects** the draft immediately with the ungrounded skills list.
  2. **Signal & Overlap Gate**:
     - If `jd_overlap.status == "insufficient_jd_signal"`: The audit **FAILS** (`InsufficientSignalError`). The reviewer halts and requests a valid technical JD.
     - Target: `achievable_overlap_ratio >= 0.70` (covers at least 70% of the JD skills present in candidate background).
  3. **Pre-Approval Single-Page Spatial Budget Gate**:
     `word_count <= 550` and `is_single_page is True` on the Markdown draft *before* any LaTeX compilation.
  4. **Iteration Cap & Exit**:
     - If all gates pass: **APPROVED**. Compile to LaTeX/PDF via `compile_cv.py`.
     - If any gate fails and iteration count $< 3$: Return structured defects to Drafter for revision.
     - If iteration count $= 3$: **HALT**. Output an Escalation Report detailing exact ungrounded claims or missing keywords for human candidate review.
