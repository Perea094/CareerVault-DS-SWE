# Open-Source Integrations (Milestones 0 & 1) Implementation Plan (Rev 3 - Definitive)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Integrate and adapt the core strengths of the primary open-source career tools (`srbhr/Resume-Matcher`, `santifer/career-ops`, `MadsLorentzen/ai-job-search`) into CareerVault: shared technical taxonomy with clause-scoped lookaheads, ATS keyword overlap scanning with clean unpolluted JD input, deterministic background grounding verification ($\text{Skills}_{\text{draft}} \subseteq \text{Skills}_{\text{background}}$), an offline-safe environment diagnostic suite with dual exit-code testing, and an adversarial Drafter-Reviewer CV tailoring workflow with subagent context isolation, backed by canonical multi-agent CLI portability and verified legal attribution.

**Architecture:** A modular Python engine and Markdown vault layout. Core components:
1. `THIRD_PARTY_LICENSES.md`: Verbatim Apache 2.0 (Sections 1–9) and MIT license texts with verified commit SHAs, audit timestamps, structural verification tests (`tests/test_licenses.py`), and strictly scoped adaptation boundaries.
2. `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`: Merged canonical agent operating instructions preserving all existing workflows, with `@AGENTS.md` imports and direct CLI tool mappings for cross-harness portability.
3. `002-cv/scripts/taxonomy.py`: Shared canonical technical taxonomy (106 curated SWE/DS terms + 14 aliases across Languages: 20, Frameworks: 14, ML/AI: 30, Data: 21, Cloud/DevOps: 21) featuring clause-scoped lookaheads, token-boundary lookups, precision-tolerant capitalized entity detection with a proper-noun allowlist, and LaTeX character unescaping.
4. `002-cv/scripts/validate_ats.py`: Upgraded with `compare_resume_to_jd`, unpolluted JD extraction (`extract_clean_jd_text`), deterministic candidate background grounding verification (`verify_grounding`), single-page budget enforcement (max 550 words for markdown drafts matching `template.tex`), and explicit non-vacuous zero-signal failure.
5. `setup_vault.py`: Upgraded with an offline-safe `--doctor` diagnostic suite adapted from `career-ops`, separating required runtime dependencies (`pypdfium2`, `pdfplumber`) from dev dependencies (`pytest`) and optional LaTeX compilers, with deterministic exit codes tested across both passing (0) and failing (1) execution paths.
6. `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` & `.agents/skills/tailored-cv/SKILL.md`: Adversarial Drafter-Reviewer workflow adapted from `ai-job-search` requiring subagent context isolation, deterministic background skill subset grounding ($\text{Skills}_{\text{draft}} \subseteq \text{Skills}_{\text{background}}$), candidate-achievable overlap threshold ($\ge 0.70$), pre-approval single-page spatial budget verification ($\le 550$ words), and a 3-iteration cap.

**Tech Stack:** Python 3.11+, pytest, pypdfium2, pdfplumber, standard library (`re`, `pathlib`, `shutil`, `json`, `sys`), Obsidian Markdown.

---

## Upstream Capability & Provenance Matrix

| Upstream Project & License | Verified Commit & Date | Upstream Capability | CareerVault Phase 1 Resolution | Adaptation Scope & Provenance Details |
|---|---|---|---|---|
| **Resume-Matcher**<br>`Apache-2.0` | `9c05e423`<br>(2026-10-03) | Set-based ATS keyword overlap matching | **ADAPT** | Adapt the set-based keyword comparison pattern ($\text{Matched} = \text{Resume} \cap \text{JD}$, $\text{Missing} = \text{JD} \setminus \text{Resume}$) from `Resume-Matcher` (`apps/frontend/lib/utils/keyword-matcher.ts`). Curate CareerVault's own 106-term DS/SWE taxonomy and clause-scoped regex rules in `002-cv/scripts/taxonomy.py`. Do NOT adapt vector DBs (Qdrant/Chroma) or Streamlit UI. Notice check verified: upstream `NOTICE` file does not exist (HTTP 404). |
| **career-ops**<br>`MIT` | `4354acfb`<br>(2026-10-03) | Environment diagnostics & health check | **ADAPT** | Port diagnostic suite concepts into `setup_vault.py` (`run_doctor_diagnostics`), adding offline safety (`check_network=False`), separating required runtime dependencies from optional compilers, and establishing deterministic exit codes. Kanban pipeline triage from career-ops is roadmapped for Milestone 4. No browser scraping code is adapted. |
| **ai-job-search**<br>`MIT` | `52f84e0f`<br>(2026-10-03) | Drafter-Reviewer prompting pattern | **ADAPT** | Adapt into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and integrate into `.agents/skills/tailored-cv/SKILL.md`, coupling the Reviewer to subagent context isolation, a deterministic background skill subset gate, an achievable $\ge 0.70$ overlap target, and a 3-iteration cap. |

---

## Scope & Milestone Sequencing

This implementation plan focuses exclusively on **Milestone 0 (Environment Baseline & Configuration)** and **Milestone 1 (Upstream Open-Source Integrations)**. Subsequent milestones are preserved in the master roadmap (`docs/superpowers/plans/2026-10-03-ecosystem-integrations.md`) and will be executed in follow-up iterations:
- **Milestone 2**: Background Note Schema, Migration & Deterministic Mechanical Gate (`scripts/verify_integrity.py`).
- **Milestone 3**: Candidate Profile Schema & Hard-Gated Opportunity Evaluation (`004-work-opportunities/scripts/scan_opportunities.py`).
- **Milestone 4**: Shared Atomic Database Concurrency (`004-work-opportunities/scripts/storage.py`) & Funnel Analytics (`pipeline_analytics.py`).
- **Milestone 5**: Scoped PII Guard (`scripts/check_pii.py`) & CI Quality Gates (`.github/workflows/ci.yml`).

---

## File Structure & Responsibilities

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Upstream verbatim license texts (Apache 2.0 §§1-9, MIT) & audit records
├── AGENTS.md                                                 # Canonical universal agent instructions (merged with existing workflows)
├── CLAUDE.md                                                 # Claude Code entry point importing @AGENTS.md & direct skill CLI mapping
├── GEMINI.md                                                 # Gemini entry point importing @AGENTS.md
├── pytest.ini                                                # Verified pythonpath configuration (existing directories only)
├── setup_vault.py                                            # Added offline-safe --doctor diagnostic suite with deterministic exit codes
├── 002-cv/
│   └── scripts/
│       ├── taxonomy.py                                       # Shared canonical taxonomy (106 terms, 14 aliases), entity detector & unescaping
│       └── validate_ats.py                                   # Keyword overlap scanner with unpolluted JD parsing & grounding verification
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer protocol with subagent context isolation
├── .agents/skills/tailored-cv/
│   └── SKILL.md                                              # Updated tailored CV skill integrating the Drafter-Reviewer loop
└── tests/
    ├── test_licenses.py                                      # Structural assertions for third-party licenses
    ├── test_taxonomy.py                                      # Unit tests for shared taxonomy, lookaheads, context-gating, entity detector
    ├── test_validate_ats.py                                  # Unit tests for keyword overlap, grounding subset, unpolluted JD, and signal check
    └── test_setup_vault.py                                   # Unit tests for offline-safe doctor diagnostics and dual exit codes
```

---

## Tasks

### Task 0: Verified Test Environment & Pytest Configuration

**Files:**
- Create: `pytest.ini`

- [ ] **Step 1: Verify baseline test suite passes**

Run: `py -3.11 -m pytest tests/ -v` (or `pytest tests/ -v`).
Expected output:
```
============================= 79 passed in ...s ==============================
```

- [ ] **Step 2: Create `pytest.ini` with verified existing pythonpaths**

Write `pytest.ini` referencing only directories that actually exist in the current workspace:
```ini
[pytest]
testpaths = tests
pythonpath =
    .
    001-background
    002-cv/scripts
    004-work-opportunities/scripts
    .agents/skills/application-tracker/scripts
```

- [ ] **Step 3: Run pytest to verify configuration succeeds**

Run: `py -3.11 -m pytest tests/ -v`
Expected: 79 passed, 0 failed.

- [ ] **Step 4: Commit changes**

```bash
git add pytest.ini
git commit -m "chore(test): configure verified pytest pythonpath with existing directories"
```

---

### Task 1: Legal Attribution, Verbatim Licenses & Structural Verification

**Files:**
- Create: `THIRD_PARTY_LICENSES.md`
- Create: `tests/test_licenses.py`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md`**

Create `THIRD_PARTY_LICENSES.md` containing full upstream license texts and audit records:

````markdown
# Third-Party Licenses & Upstream Attributions

CareerVault adapts and unifies concepts, architectures, and diagnostic patterns from open-source projects. This document records their full license texts, verified commit SHAs, audit timestamps, and explicit adaptation boundaries.

---

## 1. Resume-Matcher

- **Repository**: [https://github.com/srbhr/Resume-Matcher](https://github.com/srbhr/Resume-Matcher)
- **Author**: Saurabh Rai
- **Verified Commit**: `9c05e423` (Audited: 2026-10-03)
- **Notice Check**: Audited upstream repository; `NOTICE` file does not exist (HTTP 404).
- **License**: Apache License, Version 2.0 (January 2004)
- **Adaptation Boundaries & Provenance**:
  - **Adapted**: The set-based keyword comparison pattern ($\text{Matched} = \text{Resume} \cap \text{JD}$, $\text{Missing} = \text{JD} \setminus \text{Resume}$) is adapted from `apps/frontend/lib/utils/keyword-matcher.ts` into `002-cv/scripts/validate_ats.py` (`compare_resume_to_jd`).
  - **Original additions**: CareerVault develops its own domain-specific technical taxonomy (106 curated terms across DS, ML, SWE, and DevOps), clause-scoped context-gating rules, and capitalized entity extraction in `002-cv/scripts/taxonomy.py`.
  - **Deferred / Excluded**: No vector database (Qdrant/Chroma), PDF parsing backend, or Streamlit web UI code is copied.

### Apache License, Version 2.0 Full Text

```text
                                 Apache License
                           Version 2.0, January 2004
                        http://www.apache.org/licenses/

   TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION

   1. Definitions.

      "License" shall mean the terms and conditions for use, reproduction,
      and distribution as defined by Sections 1 through 9 of this document.

      "Licensor" shall mean the copyright owner or entity authorized by
      the copyright owner that is granting the License.

      "Legal Entity" shall mean the union of the acting entity and all
      other entities that control, are controlled by, or are under common
      control with that entity. For the purposes of this definition,
      "control" means (i) the power, direct or indirect, to cause the
      direction or management of such entity, whether by contract or
      otherwise, or (ii) ownership of fifty percent (50%) or more of the
      outstanding shares, or (iii) beneficial ownership of such entity.

      "You" (or "Your") shall mean an individual or Legal Entity
      exercising permissions granted by this License.

      "Source" form shall mean the preferred form for making modifications,
      including but not limited to software source code, documentation
      source, and configuration files.

      "Object" form shall mean any form resulting from mechanical
      transformation or translation of a Source form, including but
      not limited to compiled object code, generated documentation,
      and conversions to other media types.

      "Work" shall mean the work of authorship, whether in Source or
      Object form, made available under the License, as indicated by a
      copyright notice that is included in or attached to the work
      (an example is provided in the Appendix below).

      "Derivative Works" shall mean any work, whether in Source or Object
      form, that is based on (or derived from) the Work and for which the
      editorial revisions, annotations, elaborations, or other modifications
      represent, as a whole, an original work of authorship. For the purposes
      of this License, Derivative Works shall not include works that remain
      separable from, or merely link (or bind by name) to the interfaces of,
      the Work and Derivative Works thereof.

      "Contribution" shall mean any work of authorship, including
      the original version of the Work and any modifications or additions
      to that Work or Derivative Works thereof, that is intentionally
      submitted to Licensor for inclusion in the Work by the copyright owner
      or by an individual or Legal Entity authorized to submit on behalf of
      the copyright owner. For the purposes of this definition, "submitted"
      means any form of electronic, verbal, or written communication sent
      to the Licensor or its representatives, including but not limited to
      communication on electronic mailing lists, source code control systems,
      and issue tracking systems that are managed by, or on behalf of, the
      Licensor for the purpose of discussing and improving the Work, but
      excluding communication that is conspicuously marked or otherwise
      designated in writing by the copyright owner as "Not a Contribution."

      "Contributor" shall mean Licensor and any individual or Legal Entity
      on behalf of whom a Contribution has been received by Licensor and
      subsequently incorporated within the Work.

   2. Grant of Copyright License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      copyright license to reproduce, prepare Derivative Works of,
      publicly display, publicly perform, sublicense, and distribute the
      Work and such Derivative Works in Source or Object form.

   3. Grant of Patent License. Subject to the terms and conditions of
      this License, each Contributor hereby grants to You a perpetual,
      worldwide, non-exclusive, no-charge, royalty-free, irrevocable
      (except as stated in this section) patent license to make, have made,
      use, offer to sell, sell, import, and otherwise transfer the Work,
      where such license applies only to those patent claims licensable
      by such Contributor that are necessarily infringed by their
      Contribution(s) alone or by combination of their Contribution(s)
      with the Work to which such Contribution(s) was submitted. If You
      institute patent litigation against any entity (including a
      cross-claim or counterclaim in a lawsuit) alleging that the Work
      or a Contribution incorporated within the Work constitutes direct
      or contributory patent infringement, then any patent licenses
      granted to You under this License for that Work shall terminate
      as of the date such litigation is filed.

   4. Redistribution. You may reproduce and distribute copies of the
      Work or Derivative Works thereof in any medium, with or without
      modifications, and in Source or Object form, provided that You
      meet the following conditions:

      (a) You must give any other recipients of the Work or
          Derivative Works a copy of this License; and

      (b) You must cause any modified files to carry prominent notices
          stating that You changed the files; and

      (c) You must retain, in the Source form of any Derivative Works
          that You distribute, all copyright, patent, trademark, and
          attribution notices from the Source form of the Work,
          excluding those notices that do not pertain to any part of
          the Derivative Works; and

      (d) If the Work includes a "NOTICE" text file as part of its
          distribution, then any Derivative Works that You distribute must
          include a readable copy of the attribution notices contained
          within such NOTICE file, excluding those notices that do not
          pertain to any part of the Derivative Works, in at least one
          of the following places: within a NOTICE text file distributed
          as part of the Derivative Works; within the Source form or
          documentation, if provided along with the Derivative Works; or,
          within a display generated by the Derivative Works, if and
          wherever such third-party notices normally appear. The contents
          of the NOTICE file are for informational purposes only and
          do not modify the License. You may add Your own attribution
          notices within Derivative Works that You distribute, alongside
          or as an addendum to the NOTICE text from the Work, provided
          that such additional attribution notices cannot be construed
          as modifying the License.

      You may add Your own copyright statement to Your modifications and
      may provide additional or different license terms and conditions
      for use, reproduction, or distribution of Your modifications, or
      for any such Derivative Works as a whole, provided Your use,
      reproduction, and distribution of the Work otherwise complies with
      the conditions stated in this License.

   5. Submission of Contributions. Unless You explicitly state otherwise,
      any Contribution intentionally submitted for inclusion in the Work
      by You to the Licensor shall be under the terms and conditions of
      this License, without any additional terms or conditions.
      Notwithstanding the above, nothing herein shall supersede or modify
      the terms of any separate license agreement you may have executed
      with Licensor regarding such Contributions.

   6. Trademarks. This License does not grant permission to use the trade
      names, trademarks, service marks, or product names of the Licensor,
      except as required for reasonable and customary use in describing the
      origin of the Work and reproducing the content of the NOTICE file.

   7. Disclaimer of Warranty. Unless required by applicable law or
      agreed to in writing, Licensor provides the Work (and each
      Contributor provides its Contributions) on an "AS IS" BASIS,
      WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
      implied, including, without limitation, any warranties or conditions
      of TITLE, NON-INFRINGEMENT, MERCHANTABILITY, or FITNESS FOR A
      PARTICULAR PURPOSE. You are solely responsible for determining the
      appropriateness of using or redistributing the Work and assume any
      risks associated with Your exercise of permissions under this License.

   8. Limitation of Liability. In no event and under no legal theory,
      whether in tort (including negligence), contract, or otherwise,
      unless required by applicable law (such as deliberate and grossly
      negligent acts) or agreed to in writing, shall any Contributor be
      liable to You for damages, including any direct, indirect, special,
      incidental, or consequential damages of any character arising as a
      result of this License or out of the use or inability to use the
      Work (including but not limited to damages for loss of goodwill,
      work stoppage, computer failure or malfunction, or any and all
      other commercial damages or losses), even if such Contributor
      has been advised of the possibility of such damages.

   9. Accepting Warranty or Additional Liability. While redistributing
      the Work or Derivative Works thereof, You may choose to offer,
      and charge a fee for, acceptance of support, warranty, indemnity,
      or other liability obligations and/or rights consistent with this
      License. However, in accepting such obligations, You may act only
      on Your own behalf and on Your sole responsibility, not on behalf
      of any other Contributor, and only if You agree to indemnify,
      defend, and hold each Contributor harmless for any liability
      incurred by, or claims asserted against, such Contributor by reason
      of your accepting any such warranty or additional liability.

   END OF TERMS AND CONDITIONS
```

---

## 2. career-ops

- **Repository**: [https://github.com/santifer/career-ops](https://github.com/santifer/career-ops)
- **Author**: Santiago Fernández de Valderrama
- **Verified Commit**: `4354acfb` (Audited: 2026-10-03)
- **License**: MIT License
- **Adaptation Boundaries**:
  - **Adapted**: The diagnostic health check concept is adapted into `setup_vault.py` (`run_doctor_diagnostics`), adding offline safety (`check_network=False`) and separating runtime vs. dev dependencies.
  - **Roadmapped**: The Obsidian Kanban pipeline structure and application stage lifecycle from career-ops are roadmapped for Milestone 4.
  - **Excluded**: No live browser scraping or anti-bot bypass code is copied.

### MIT License Full Text (Verbatim Upstream)

```text
MIT License

Copyright (c) 2026 Santiago Fernández de Valderrama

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
- **Verified Commit**: `52f84e0f` (Audited: 2026-10-03)
- **License**: MIT License
- **Adaptation Boundaries**:
  - **Adapted**: The 2-agent Drafter-Reviewer prompting pattern is adapted into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and `.agents/skills/tailored-cv/SKILL.md`.
  - **CareerVault Extensions**: Reviewer agent subagent context isolation, deterministic grounding subset validation against verified background records ($\text{Skills}_{\text{draft}} \subseteq \text{Skills}_{\text{background}}$), achievable keyword overlap threshold ($\ge 0.70$), pre-approval single-page budget enforcement via `validate_ats.py` ($\le 550$ words), and a 3-iteration cap.

### MIT License Full Text (Verbatim Upstream)

```text
MIT License

Copyright (c) 2026 Mads Lorentzen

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
````

- [ ] **Step 2: Create `tests/test_licenses.py` asserting license structure and sections**

Write `tests/test_licenses.py`:
```python
import unittest
from pathlib import Path

class TestThirdPartyLicenses(unittest.TestCase):
    def test_third_party_licenses_structure_and_sections(self):
        lic_file = Path("THIRD_PARTY_LICENSES.md")
        self.assertTrue(lic_file.exists(), "THIRD_PARTY_LICENSES.md must exist at root")
        content = lic_file.read_text(encoding="utf-8")

        # 1. Assert full Apache License 2.0 sections are present
        self.assertIn("Apache License", content)
        self.assertIn("1. Definitions.", content)
        self.assertIn("2. Grant of Copyright License.", content)
        self.assertIn("3. Grant of Patent License.", content)
        self.assertIn("4. Redistribution.", content)
        self.assertIn("5. Submission of Contributions.", content)
        self.assertIn("6. Trademarks.", content)
        self.assertIn("7. Disclaimer of Warranty.", content)
        self.assertIn("8. Limitation of Liability.", content)
        self.assertIn("9. Accepting Warranty or Additional Liability.", content)

        # 2. Assert MIT license entries and verified copyright lines
        self.assertIn("Copyright (c) 2026 Santiago Fernández de Valderrama", content)
        self.assertIn("Copyright (c) 2026 Mads Lorentzen", content)

        # 3. Assert verified commit SHAs are recorded
        self.assertIn("9c05e423", content)
        self.assertIn("4354acfb", content)
        self.assertIn("52f84e0f", content)

if __name__ == "__main__":
    unittest.main()
```

- [ ] **Step 3: Run pytest to verify license test passes**

Run: `py -3.11 -m pytest tests/test_licenses.py -v`
Expected: 1 passed (80 passed across suite: 79 baseline + 1 new).

- [ ] **Step 4: Commit changes**

```bash
git add THIRD_PARTY_LICENSES.md tests/test_licenses.py
git commit -m "docs: add verified third-party licenses with structural assertions"
```

---

### Task 2: Multi-Agent CLI Portability & Workflow Merge (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`)

**Files:**
- Modify: `AGENTS.md`
- Create: `CLAUDE.md`
- Modify: `GEMINI.md`

- [ ] **Step 1: Merge canonical `AGENTS.md` preserving all existing workflows**

Update `AGENTS.md` to merge all existing sections from `GEMINI.md` (Workflow 0 Onboarding, Workflow 1 Opportunity Intake, Workflow 2 Tailoring CVs, Workflow 3 Background Maintenance, and Section 5 Obsidian CLI Guidelines) with explicit cross-harness CLI command mappings, truthful verification standards (deterministic checking, no "zero-hallucination" marketing claims), and cross-platform test invocation:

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
```

- [ ] **Step 2: Create `CLAUDE.md` and update `GEMINI.md` with `@AGENTS.md` imports**

Write `CLAUDE.md`:
```markdown
# Claude Code Operating Instructions

@AGENTS.md

## Direct Skill CLI Invocations
Claude Code executes CareerVault capabilities via direct CLI commands:
- **tailored-cv**: `python 002-cv/scripts/validate_ats.py <file> --jd-file <jd_path> --background-dir 001-background/`
- **vault-doctor**: `python setup_vault.py --doctor`
- **compile-cv**: `python 002-cv/scripts/compile_cv.py <file.tex>`
```

Write `GEMINI.md`:
```markdown
# Gemini Operating Instructions

@AGENTS.md
```

- [ ] **Step 3: Run pytest to ensure zero regressions**

Run: `py -3.11 -m pytest tests/ -v`
Expected: 80 passed.

- [ ] **Step 4: Commit changes**

```bash
git add AGENTS.md CLAUDE.md GEMINI.md
git commit -m "fix(agents): merge canonical AGENTS.md with preserved workflows and CLI tool mappings"
```

---

### Task 3: Shared Canonical Technical Taxonomy & Entity Extractor (`002-cv/scripts/taxonomy.py`)

**Files:**
- Create: `002-cv/scripts/taxonomy.py`
- Create: `tests/test_taxonomy.py`

- [ ] **Step 1: Write failing tests in `tests/test_taxonomy.py`**

Create `tests/test_taxonomy.py` with 9 rigorous test cases covering recall fixtures, negative gating, proper-noun allowlisting, lookaheads, and unescaping:
```python
import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "002-cv", "scripts")))
from taxonomy import extract_technical_terms, normalize_alias, detect_unrecognized_entities

def test_real_world_jd_recall_fixture():
    # Realistic JD lines covering bare-term usage for every gated term
    jd_snippets = [
        ("Looking for a backend engineer experienced in Node.js and Express.", "express"),
        ("Deploy microservices to AWS, GCP, or Azure.", "azure"),
        ("Experience packaging applications with Helm and Docker.", "helm"),
        ("Process real-time event streams using Spark and Kafka.", "spark"),
        ("Scale distributed training jobs with Ray and PyTorch.", "ray"),
        ("Develop iOS applications using Swift and SwiftUI.", "swift"),
        ("Build web user interfaces using modern React and Vue.", "react"),
        ("Experience building RESTful microservices and GraphQL endpoints.", "rest"),
        ("Proficiency in core systems languages: Python, R, SQL, C, and Go.", "r"),
        ("Systems programming in C and C++.", "c"),
        ("Backend development in Go and Docker.", "go"),
    ]
    for text, expected in jd_snippets:
        terms = extract_technical_terms(text)
        assert expected in terms, f"Expected '{expected}' in '{text}', got {terms}"

def test_negative_context_gating():
    # Negative assertions ensuring common English words never match as tech skills
    negative_snippets = [
        ("We express interest in your profile.", "express"),
        ("We express interest in candidate; required: backend, API.", "express"),
        ("Data encrypted at rest.", "rest"),
        ("A ray of hope for the company.", "ray"),
        ("Spring semester begins in January 2026.", "spring"),
        ("Swift action was taken by leadership.", "swift"),
        ("Ideas that spark innovation.", "spark"),
        ("In a nutshell, we are a fast growing team.", "shell"),
        ("At the helm of the organization.", "helm"),
        ("Under azure skies on the coast.", "azure"),
        ("Strong R&D background.", "r"),
        ("A real go-getter attitude.", "go"),
        ("React to customer inquiries.", "react"),
        ("Take Vitamin C daily.", "c"),
        ("We use TF-IDF for text ranking.", "tensorflow"),
    ]
    for text, forbidden in negative_snippets:
        terms = extract_technical_terms(text)
        assert forbidden not in terms, f"Forbidden '{forbidden}' should NOT be in '{text}', got {terms}"

def test_rest_coexistence_with_at_rest():
    # Clause-scoped REST check: 'at rest' must not kill legitimate 'REST APIs' in same text
    text = "All database records are encrypted at rest, and exposed to clients via REST APIs."
    terms = extract_technical_terms(text)
    assert "rest" in terms

def test_bare_react_and_vue_detection():
    assert "react" in extract_technical_terms("Strong experience with React and Redux.")
    assert "react" in extract_technical_terms("Front-end development with React.js and TypeScript.")
    assert "vue" in extract_technical_terms("Built interactive UI using Vue and Vuex.")
    assert "vue" in extract_technical_terms("Frontend stack: Vue.js and Tailwind.")

def test_bare_node_vs_nodejs():
    assert "node.js" not in extract_technical_terms("Compute node and cluster node architecture.")
    assert "node.js" in extract_technical_terms("Built microservices with Node.js and Express.")
    assert "node.js" in extract_technical_terms("Fullstack developer using NodeJS and React.")

def test_special_character_lookaheads_and_latex_unescaping():
    # Punctuation lookaheads including LaTeX escaped entities (C\#, \&)
    text = r"Tech stack: C++, C\#, .NET, Node.js, React.js."
    terms = extract_technical_terms(text)
    assert "c++" in terms
    assert "c#" in terms
    assert ".net" in terms
    assert "node.js" in terms
    assert "react" in terms

def test_delimited_lists_for_short_languages():
    text = "Skills: Python, R, SQL, C, Go | Secondary: Swift, Kotlin | Systems: C/C++"
    terms = extract_technical_terms(text)
    assert "python" in terms
    assert "r" in terms
    assert "sql" in terms
    assert "c" in terms
    assert "go" in terms
    assert "swift" in terms
    assert "c++" in terms

def test_alias_normalization():
    assert normalize_alias("golang") == "go"
    assert normalize_alias("postgres") == "postgresql"
    assert normalize_alias("k8s") == "kubernetes"
    assert normalize_alias("scikit_learn") == "scikit-learn"
    assert normalize_alias("sklearn") == "scikit-learn"
    assert normalize_alias("tf") == "tf"

def test_broad_data_science_and_swe_coverage():
    # Ray appears in middle of list with Kafka and TensorRT
    text = (
        "Built pipelines with PySpark, Kafka, Ray, TensorRT, PyTorch, and CUDA. "
        "Deployed on Docker, Kubernetes, Helm, and Microsoft Azure. "
        "Stored in Redis, PostgreSQL, and Snowflake. Workflows in Airflow and DBT."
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
    assert "helm" in terms
    assert "azure" in terms
    assert "redis" in terms
    assert "postgresql" in terms
    assert "snowflake" in terms
    assert "airflow" in terms
    assert "dbt" in terms

def test_detect_unrecognized_entities_with_proper_noun_allowlist():
    # Capitalized tools detected, while proper nouns, cities, and concepts are excluded
    text = (
        "In San Francisco, implemented Computer Vision caching using Redis "
        "and NovelCustomFramework with HighPerfLib to improve latency."
    )
    unrecognized = detect_unrecognized_entities(text)
    assert "NovelCustomFramework" in unrecognized
    assert "HighPerfLib" in unrecognized
    assert "Redis" not in unrecognized
    assert "San" not in unrecognized
    assert "Francisco" not in unrecognized
    assert "Computer" not in unrecognized
    assert "Vision" not in unrecognized
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_taxonomy.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'taxonomy'`

- [ ] **Step 3: Implement `002-cv/scripts/taxonomy.py`**

Write `002-cv/scripts/taxonomy.py`:
```python
#!/usr/bin/env python3
"""
Shared Technical Taxonomy & Entity Extractor.
Adapted from Resume-Matcher concepts (Saurabh Rai, Apache 2.0).

Prominent Notice under Apache License 2.0 §4(b):
Modified 2026-10-03 by CareerVault: Implements domain-curated technical taxonomy
(106 terms across DS, ML, SWE, DevOps), clause-scoped context lookaheads for polysemic words,
LaTeX character unescaping, and proper-noun allowlisted entity detection.
"""

import re
import sys
from pathlib import Path
from typing import Set, Dict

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
    "fast-api": "fastapi",
    "pyspark": "pyspark",
}

# Curated set of exactly 106 canonical technical terms:
# Languages: 20 | Frameworks & Web: 14 | ML & AI: 30 | Data Systems: 21 | Cloud & DevOps: 21
CANONICAL_TERMS: Set[str] = {
    # Programming Languages (20)
    "python", "go", "java", "c++", "c#", "rust", "c", "r", "sql", "scala", "kotlin",
    "typescript", "javascript", "bash", "shell", "ruby", "php", "swift", "dart", "matlab",
    # Frameworks & Libraries (14)
    "react", "vue", "angular", "node.js", "express", "fastapi", "flask", "django",
    "spring", "spring boot", ".net", "asp.net", "next.js", "svelte",
    # Machine Learning & AI (30)
    "pytorch", "tensorflow", "keras", "scikit-learn", "pandas", "numpy", "scipy",
    "opencv", "yolo", "cuda", "cudnn", "tensorrt", "onnx", "onnx runtime", "hugging face",
    "transformers", "langchain", "llamaindex", "faiss", "chromadb", "qdrant", "weaviate",
    "ray", "deepspeed", "peft", "lora", "vllm", "xgboost", "lightgbm", "catboost",
    # Data Systems & Engineering (21)
    "postgresql", "mysql", "redis", "mongodb", "elasticsearch", "cassandra", "dynamodb",
    "sqlite", "kafka", "rabbitmq", "spark", "pyspark", "flink", "hadoop", "airflow",
    "dbt", "snowflake", "bigquery", "redshift", "clickhouse", "duckdb",
    # Cloud, Containers & DevOps (21)
    "docker", "kubernetes", "helm", "terraform", "ansible", "aws", "gcp", "azure",
    "linux", "git", "github actions", "gitlab ci", "jenkins", "prometheus", "grafana",
    "nginx", "envoy", "graphql", "rest", "grpc", "protobuf"
}

# Polysemic terms requiring strict clause-scoped context gating
GATED_TERMS: Set[str] = {
    "c", "r", "go", "react", "vue", "express", "rest", "ray", "spring", "swift",
    "spark", "shell", "helm", "azure", "c++", "c#", ".net", "node.js", "next.js"
}

ENGLISH_STOPWORDS: Set[str] = {
    "and", "the", "a", "an", "this", "our", "new", "for", "with", "using", "via",
    "in", "to", "of", "by", "on", "at", "we", "is", "are", "from", "implemented"
}

PROPER_NOUN_ALLOWLIST: Set[str] = {
    "computer", "vision", "transfer", "learning", "deep", "machine", "data", "science",
    "engineering", "systems", "software", "artificial", "intelligence", "university",
    "college", "school", "san", "francisco", "boston", "new", "york", "austin", "london",
    "berlin", "june", "july", "august", "september", "october", "november", "december",
    "january", "february", "march", "april", "may"
}


def normalize_alias(term: str) -> str:
    """Normalizes tech alias to canonical identifier."""
    t = term.strip().lower()
    return TECH_ALIASES.get(t, t)


def unescape_latex_entities(text: str) -> str:
    """Unescapes common LaTeX special character sequences (e.g., C\\# -> C#, \\& -> &)."""
    return re.sub(r'\\([#&%_\$])', r'\1', text)


def extract_technical_terms(text: str) -> Set[str]:
    """
    Extracts canonical technical terms from text using clause-scoped patterns
    and curated vocabulary lookup, preventing false positives on common English words.
    """
    if not text:
        return set()

    clean_text = unescape_latex_entities(text)
    found_terms: Set[str] = set()

    # 1. Punctuation-sensitive matches
    if re.search(r"(?<![\w#+])C\+\+(?![\w#+])", clean_text, re.IGNORECASE):
        found_terms.add("c++")
    if re.search(r"(?<![\w#+])C#(?![\w#+])", clean_text, re.IGNORECASE):
        found_terms.add("c#")
    if re.search(r"(?<!\w)\.NET(?!\w)", clean_text, re.IGNORECASE):
        found_terms.add(".net")
    if re.search(r"(?<!\w)(?:Node\.js|NodeJS)(?!\w)", clean_text, re.IGNORECASE):
        found_terms.add("node.js")
    if re.search(r"(?<!\w)(?:Next\.js|NextJS)(?!\w)", clean_text, re.IGNORECASE):
        found_terms.add("next.js")

    # 2. Context-gated polysemic English words (clause-scoped)
    # React: matches React, ReactJS, React.js, React Native, rejects 'react to / with'
    if re.search(r"\b(?:React\.js|ReactJS|React\s+Native)\b", clean_text, re.IGNORECASE) or re.search(r"\bReact\b(?!\s+(?:to|with|against)\b)", clean_text):
        found_terms.add("react")

    # Vue: matches Vue, VueJS, Vue.js
    if re.search(r"\b(?:Vue\.js|VueJS)\b", clean_text, re.IGNORECASE) or re.search(r"\bVue\b", clean_text):
        found_terms.add("vue")

    # Express: matches Express.js or Express not immediately followed by non-technical nouns
    for m in re.finditer(r"\bExpress(?:\.js|JS)?\b", clean_text, re.IGNORECASE):
        if re.search(r"\bExpress(?:\.js|JS)\b", m.group(0), re.IGNORECASE):
            found_terms.add("express")
            break
        suffix = clean_text[m.end():min(len(clean_text), m.end() + 20)].lower()
        if not re.search(r"^\s*(?:interest|concern|gratitude|delivery|mail|lane|train|bus)\b", suffix):
            found_terms.add("express")
            break

    # REST: matches REST/RESTful, clause-checked so 'at rest' does not veto other REST occurrences
    for m in re.finditer(r"\bREST(?:ful)?\b", clean_text):
        start = m.start()
        prefix = clean_text[max(0, start - 3):start].lower()
        suffix = clean_text[m.end():min(len(clean_text), m.end() + 3)].lower()
        if prefix != "at " and suffix != " of":
            found_terms.add("rest")
            break

    # Ray: capitalized Ray not preceded by X- and not followed by 'of', when in list or cluster context
    for m in re.finditer(r"(?<![xX]-)\bRay\b(?!\s+of\b)", clean_text):
        start, end = m.start(), m.end()
        prefix = clean_text[max(0, start - 15):start]
        suffix = clean_text[end:min(len(clean_text), end + 15)]
        if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
            found_terms.add("ray")
            break
        if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE):
            found_terms.add("ray")
            break
        if re.search(r"^\s+(?:framework|cluster|core)\b", suffix, re.IGNORECASE):
            found_terms.add("ray")
            break

    # Spring: Spring Boot/MVC/framework or Spring not followed by academic term/year
    if re.search(r"\bSpring\s+(?:Boot|MVC|framework|Data)\b", clean_text, re.IGNORECASE) or re.search(r"\bSpring\b(?!\s+(?:semester|term|break|summer|20\d\d)\b)", clean_text):
        found_terms.add("spring")

    # Swift: Swift not followed by non-technical nouns
    if re.search(r"\bSwift(?:UI)?\b(?!\s+(?:action|response|manner|resolution|pace|recovery|progress|delivery)\b)", clean_text):
        found_terms.add("swift")

    # Spark: Spark not followed by innovation/interest/debate
    if re.search(r"\b(?:Apache\s+)?Spark\b(?!\s+(?:interest|innovation|debate|creativity|discussions?|ideas?)\b)", clean_text, re.IGNORECASE):
        found_terms.add("spark")

    # Shell: shell script/scripting or bash/unix/linux shell
    if re.search(r"\b(?:shell\s+script(?:ing|s)?|(?:bash|unix|linux)\s+shell)\b", clean_text, re.IGNORECASE):
        found_terms.add("shell")

    # Helm: Helm not preceded by at/take/under the
    for m in re.finditer(r"\bHelm\b", clean_text):
        start = m.start()
        prefix = clean_text[max(0, start - 15):start].lower()
        if not re.search(r"\b(?:at|take|under)\s+(?:the\s+)?$", prefix):
            found_terms.add("helm")
            break

    # Azure: Azure not followed by non-technical words
    if re.search(r"\b(?:Microsoft\s+)?Azure\b(?!\s+(?:sky|blue|waters?|coast)\b)", clean_text, re.IGNORECASE):
        found_terms.add("azure")

    # Short language identifiers: Go, R, C
    # Go: Golang, slash-adjacent, or Go in lists/conjunctions (rejects Go-getter, Go to)
    if re.search(r"\bGolang\b", clean_text, re.IGNORECASE) or re.search(r"(?:/Go\b|\bGo/)", clean_text):
        found_terms.add("go")
    else:
        for m in re.finditer(r"\bGo\b", clean_text):
            start, end = m.start(), m.end()
            suffix = clean_text[end:min(len(clean_text), end + 15)].lower()
            if re.search(r"^\s*-\s*\w+", suffix) or re.search(r"^\s+to\b", suffix):
                continue
            prefix = clean_text[max(0, start - 15):start]
            if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
                found_terms.add("go")
                break
            if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE) or re.search(r"^\s+(?:and|or)\s+\w+", suffix, re.IGNORECASE):
                found_terms.add("go")
                break
            if re.search(r"\b(?:languages?|skills?|tools?)\s*:\s*.*$", prefix, re.IGNORECASE):
                found_terms.add("go")
                break

    # R: R programming/script/studio or delimited R (rejects R&D, R & D)
    if re.search(r"\bR\s+(?:programming|language|script|studio)\b", clean_text, re.IGNORECASE) or re.search(r"(?:/R\b|\bR/)", clean_text):
        found_terms.add("r")
    else:
        for m in re.finditer(r"\bR\b", clean_text):
            start, end = m.start(), m.end()
            suffix = clean_text[end:min(len(clean_text), end + 15)]
            if re.search(r"^\s*&\s*[Dd]\b", suffix):
                continue
            prefix = clean_text[max(0, start - 15):start]
            if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
                found_terms.add("r")
                break
            if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE) or re.search(r"^\s+(?:and|or)\s+\w+", suffix, re.IGNORECASE):
                found_terms.add("r")
                break
            if re.search(r"\b(?:languages?|skills?|tools?)\s*:\s*.*$", prefix, re.IGNORECASE):
                found_terms.add("r")
                break

    # C: C programming/language, C/C++, or delimited C (rejects Vitamin C)
    if re.search(r"\bC\s+(?:programming|language)\b", clean_text, re.IGNORECASE) or re.search(r"\bC/C\+\+|\bC\+\+/C\b", clean_text):
        found_terms.add("c")
    else:
        for m in re.finditer(r"\bC\b", clean_text):
            start, end = m.start(), m.end()
            prefix = clean_text[max(0, start - 15):start]
            suffix = clean_text[end:min(len(clean_text), end + 15)].lower()
            if re.search(r"^\s+(?:team|grade|schedule|vitamin)\b", suffix):
                continue
            if re.search(r"[,|/:]\s*$", prefix) or re.search(r"^\s*[,|/]", suffix):
                found_terms.add("c")
                break
            if re.search(r"\b(?:and|or|with|using|in)\s*$", prefix, re.IGNORECASE) or re.search(r"^\s+(?:and|or)\s+\w+", suffix, re.IGNORECASE):
                found_terms.add("c")
                break
            if re.search(r"\b(?:languages?|skills?|tools?)\s*:\s*.*$", prefix, re.IGNORECASE):
                found_terms.add("c")
                break

    # 3. Standard terms lookup (ungated)
    text_lower = clean_text.lower()
    for term in CANONICAL_TERMS:
        if term in GATED_TERMS:
            continue
        if re.search(rf"\b{re.escape(term)}\b", text_lower):
            found_terms.add(term)

    # 4. Aliases
    for alias, canon in TECH_ALIASES.items():
        if alias in ("go", "r", "c"):
            continue
        if re.search(rf"\b{re.escape(alias)}\b", text_lower):
            found_terms.add(canon)

    return found_terms


def detect_unrecognized_entities(text: str) -> Set[str]:
    """
    Scans for capitalized tool/framework tokens inside technical preposition clauses
    ('using X and Y', 'with X', 'via X') that are not present in canonical taxonomy,
    filtering common English stopwords and proper nouns.
    """
    if not text:
        return set()

    clean_text = unescape_latex_entities(text)
    unrecognized: Set[str] = set()
    known_canonicals = {t.lower() for t in CANONICAL_TERMS}
    known_aliases = {a.lower() for a in TECH_ALIASES}

    # Extract clauses after technical prepositions up to clause boundaries
    matches = re.findall(
        r"\b(?:using|with|via|in)\s+([\w\s,]+?)(?=\s+\b(?:using|with|via|in|for|to|on|at|by)\b|[.;\n]|$)",
        clean_text,
        re.IGNORECASE
    )

    for clause in matches:
        words = re.findall(r"\b[A-Z][A-Za-z0-9_]+\b", clause)
        for word in words:
            w_low = word.lower()
            if (
                w_low not in known_canonicals
                and w_low not in known_aliases
                and w_low not in ENGLISH_STOPWORDS
                and w_low not in PROPER_NOUN_ALLOWLIST
            ):
                if len(word) > 2:
                    unrecognized.add(word)

    return unrecognized
```

- [ ] **Step 4: Run tests to verify pass**

Run: `py -3.11 -m pytest tests/test_taxonomy.py -v`
Expected: 10 passed (90 passed across suite).

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with clause-scoped lookaheads and entity detector"
```

---

### Task 4: Keyword Overlap Scanner, Unpolluted JD Parsing & Grounding Gate in `validate_ats.py`

**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Write failing tests in `tests/test_validate_ats.py`**

Append to `tests/test_validate_ats.py`:
```python
    def test_compare_resume_to_jd_with_taxonomy(self):
        from validate_ats import compare_resume_to_jd
        resume = (
            "Software Engineer with experience in Python, SQL, Docker, and PostgreSQL. "
            "Built data processing pipelines with PySpark and Kafka."
        )
        jd = "Requirements: Python, SQL, Docker, Kubernetes, PyTorch, and AWS."
        
        result = compare_resume_to_jd(resume, jd)
        self.assertEqual(result["status"], "ok")
        self.assertGreater(result["raw_overlap_ratio"], 0.0)
        self.assertIn("python", result["matched_skills"])
        self.assertIn("sql", result["matched_skills"])
        self.assertIn("docker", result["matched_skills"])
        self.assertIn("kubernetes", result["missing_skills"])

    def test_compare_resume_to_jd_insufficient_signal(self):
        from validate_ats import compare_resume_to_jd
        resume = "Software Engineer with Python and Docker."
        jd_garbled = "Looking for enthusiastic and passionate team players."
        
        result = compare_resume_to_jd(resume, jd_garbled)
        self.assertEqual(result["status"], "insufficient_jd_signal")
        self.assertEqual(result["raw_overlap_ratio"], 0.0)
        self.assertEqual(result["total_jd_skills"], 0)
        self.assertIn("warning", result)

    def test_extract_clean_jd_text_strips_notes_and_yaml(self):
        from validate_ats import extract_clean_jd_text
        raw_jd = """---
company: Stripe
status: wishlist
---
## Job Description
We are looking for a Software Engineer with Python and Docker.

## Candidate Evaluation
Match: Python, Docker. Missing: Kubernetes. Candidate would be a strong fit.
"""
        clean = extract_clean_jd_text(raw_jd)
        self.assertNotIn("Kubernetes", clean)
        self.assertNotIn("Candidate Evaluation", clean)
        self.assertIn("Python", clean)

    def test_verify_grounding_detects_ungrounded_skills(self):
        import tempfile
        from validate_ats import verify_grounding
        with tempfile.TemporaryDirectory() as tmpdir:
            bg_dir = Path(tmpdir)
            (bg_dir / "exp.md").write_text("Engineered caching in Python, Redis, and MLflow.", encoding="utf-8")

            # Grounded draft
            ok_draft = "Developed caching services in Python and Redis using MLflow."
            res_ok = verify_grounding(ok_draft, bg_dir)
            self.assertTrue(res_ok["is_grounded"])
            self.assertEqual(len(res_ok["ungrounded_skills"]), 0)

            # Ungrounded draft (Kubernetes is not in background)
            bad_draft = "Developed caching services in Python and Kubernetes using NovelInternalTool."
            res_bad = verify_grounding(bad_draft, bg_dir)
            self.assertFalse(res_bad["is_grounded"])
            self.assertIn("kubernetes", res_bad["ungrounded_skills"])
            self.assertIn("NovelInternalTool", res_bad["ungrounded_entities"])

    def test_detect_unrecognized_entities_in_validate_ats(self):
        resume = "Implemented caching using Redis and CustomInternalCache to improve latency."
        result = validate_ats.scan_text_for_ats(resume, file_path="draft.md")
        self.assertIn("unrecognized_entities", result)
        self.assertIn("CustomInternalCache", result["unrecognized_entities"])
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_validate_ats.py -k test_compare_resume_to_jd_with_taxonomy -v`
Expected: FAIL with `ImportError: cannot import name 'compare_resume_to_jd'`

- [ ] **Step 3: Implement clean JD parsing, grounding verification, and unescaping in `002-cv/scripts/validate_ats.py`**

In `002-cv/scripts/validate_ats.py`:
1. Add custom exception:
```python
class UngroundedSkillError(Exception):
    """Raised when resume draft contains technical skills not grounded in candidate background notes."""
    pass
```
2. Import `taxonomy`:
```python
try:
    from taxonomy import extract_technical_terms, detect_unrecognized_entities, unescape_latex_entities
except ImportError:
    scripts_dir = Path(__file__).resolve().parent
    if str(scripts_dir) not in sys.path:
        sys.path.insert(0, str(scripts_dir))
    from taxonomy import extract_technical_terms, detect_unrecognized_entities, unescape_latex_entities
```
3. Update `strip_resume_markup`:
```python
    # Unescape LaTeX escaped entities (\# -> #, \& -> &, \% -> %, \_ -> _, \$ -> $)
    text = unescape_latex_entities(text)
```
4. Implement `extract_clean_jd_text`:
```python
def extract_clean_jd_text(raw_text: str) -> str:
    """Strips YAML frontmatter and discards candidate-side evaluation notes from JD notes."""
    text = re.sub(r'^---\s*\n.*?\n---\s*\n', '', raw_text, flags=re.DOTALL)
    parts = re.split(
        r'\n##\s+(?:Candidate Evaluation|Evaluation|Evaluation Notes|Vault Evaluation|Notes|Match & Gap)\b',
        text,
        flags=re.IGNORECASE
    )
    return parts[0].strip()
```
5. Implement `compare_resume_to_jd`:
```python
def compare_resume_to_jd(resume_text: str, jd_text: str, background_skills: Set[str] = None) -> Dict[str, Any]:
    """
    Compares resume technical keywords against clean job description keywords.
    Computes both raw JD overlap and candidate-achievable overlap against background.
    """
    resume_skills = extract_technical_terms(resume_text)
    clean_jd = extract_clean_jd_text(jd_text)
    jd_skills = extract_technical_terms(clean_jd)

    total_jd = len(jd_skills)
    if total_jd == 0:
        return {
            "status": "insufficient_jd_signal",
            "matched_skills": [],
            "missing_skills": [],
            "extra_skills": sorted(list(resume_skills)),
            "raw_overlap_ratio": 0.0,
            "achievable_overlap_ratio": 0.0,
            "total_jd_skills": 0,
            "total_resume_skills": len(resume_skills),
            "warning": "No technical skills from the taxonomy were detected in the job description."
        }

    matched = sorted(list(resume_skills & jd_skills))
    missing = sorted(list(jd_skills - resume_skills))
    extra = sorted(list(resume_skills - jd_skills))
    raw_overlap_ratio = round(len(matched) / total_jd, 3)

    achievable_overlap_ratio = raw_overlap_ratio
    if background_skills is not None:
        eligible_target_skills = jd_skills & background_skills
        if len(eligible_target_skills) > 0:
            achievable_overlap_ratio = round(len(set(matched) & eligible_target_skills) / len(eligible_target_skills), 3)

    return {
        "status": "ok",
        "matched_skills": matched,
        "missing_skills": missing,
        "extra_skills": extra,
        "raw_overlap_ratio": raw_overlap_ratio,
        "achievable_overlap_ratio": achievable_overlap_ratio,
        "total_jd_skills": total_jd,
        "total_resume_skills": len(resume_skills)
    }
```
6. Implement `verify_grounding`:
```python
def verify_grounding(draft_text: str, background_dir: Union[str, Path]) -> Dict[str, Any]:
    """
    Verifies that all technical skills and frameworks in the draft resume are
    grounded in candidate background notes.
    """
    bg_path = Path(background_dir)
    if not bg_path.exists():
        raise FileNotFoundError(f"Background directory not found: {bg_path}")

    bg_texts = []
    for md_file in bg_path.rglob("*.md"):
        if "templates" in md_file.parts:
            continue
        try:
            bg_texts.append(md_file.read_text(encoding="utf-8", errors="replace"))
        except Exception:
            pass

    combined_bg = "\n".join(bg_texts)
    bg_skills = extract_technical_terms(combined_bg)
    draft_skills = extract_technical_terms(draft_text)
    ungrounded_skills = sorted(list(draft_skills - bg_skills))

    unrec = detect_unrecognized_entities(draft_text)
    combined_bg_lower = combined_bg.lower()
    ungrounded_entities = [e for e in sorted(list(unrec)) if e.lower() not in combined_bg_lower]

    is_grounded = (len(ungrounded_skills) == 0) and (len(ungrounded_entities) == 0)
    return {
        "is_grounded": is_grounded,
        "ungrounded_skills": ungrounded_skills,
        "ungrounded_entities": ungrounded_entities,
        "draft_skills": sorted(list(draft_skills)),
        "background_skills": sorted(list(bg_skills))
    }
```
7. In `scan_text_for_ats`, enforce page-budget word count ($\le 550$ words for Markdown drafts) and extract unrecognized entities:
```python
    # Geometry of 002-cv/template.tex supports up to 550 words before page overflow
    max_words = 550 if file_path.endswith(".md") else 750
    is_single_page = (word_count <= max_words)
    unrec = detect_unrecognized_entities(text)
    if unrec:
        warnings.append(f"Unrecognized potential technical frameworks detected: {', '.join(sorted(unrec))}")
```
8. Add `--jd-file`, `--background-dir`, and `--max-words` to CLI argument parser in `main()`.

- [ ] **Step 4: Run tests to verify pass**

Run: `py -3.11 -m pytest tests/test_validate_ats.py -v`
Expected: 13 passed (93 passed across suite).

- [ ] **Step 5: Commit changes**

```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): integrate grounding verification, unpolluted JD parsing, and page budget into validate_ats.py"
```

---

### Task 5: Offline-Safe Vault Doctor Diagnostics with Environment-Independent Dual Exit Codes

**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Write failing tests in `tests/test_setup_vault.py` covering both exit 0 and exit 1**

Append to `tests/test_setup_vault.py`:
```python
    def test_doctor_diagnostics_offline_deterministic(self):
        from setup_vault import run_doctor_diagnostics
        report = run_doctor_diagnostics(check_network=False)
        self.assertIn("python", report)
        self.assertIn("runtime_dependencies", report)
        self.assertIn("dev_dependencies", report)
        self.assertIn("compilers", report)
        self.assertFalse(report["network_checked"])
        self.assertIn("runtime_passed", report)
        self.assertTrue(report["python"]["version_ok"])

    def test_doctor_cli_exit_codes_pass_and_fail(self):
        # 1. Test passing branch (exit 0) with mocked passing dependencies
        mock_pass = {
            "python": {"version": "3.11.0", "version_ok": True},
            "runtime_dependencies": {"pypdfium2": True, "pdfplumber": True},
            "dev_dependencies": {"pytest": True},
            "compilers": {},
            "obsidian_cli": False,
            "network_checked": False,
            "network_ok": None,
            "runtime_passed": True
        }
        with patch("setup_vault.run_doctor_diagnostics", return_value=mock_pass):
            with patch("sys.argv", ["setup_vault.py", "--doctor"]):
                with patch("builtins.print"):
                    with self.assertRaises(SystemExit) as cm:
                        setup_vault.main()
                    self.assertEqual(cm.exception.code, 0)

        # 2. Test failing branch (exit 1) with mocked missing dependency
        mock_fail = dict(mock_pass)
        mock_fail["runtime_passed"] = False
        mock_fail["runtime_dependencies"] = {"pypdfium2": False, "pdfplumber": True}
        with patch("setup_vault.run_doctor_diagnostics", return_value=mock_fail):
            with patch("sys.argv", ["setup_vault.py", "--doctor"]):
                with patch("builtins.print"):
                    with self.assertRaises(SystemExit) as cm:
                        setup_vault.main()
                    self.assertEqual(cm.exception.code, 1)
```

- [ ] **Step 2: Run test to verify failure**

Run: `py -3.11 -m pytest tests/test_setup_vault.py -k test_doctor_diagnostics_offline_deterministic -v`
Expected: FAIL with `ImportError: cannot import name 'run_doctor_diagnostics'`

- [ ] **Step 3: Implement `run_doctor_diagnostics` in `setup_vault.py`**

In `setup_vault.py`:
```python
def run_doctor_diagnostics(check_network: bool = False) -> Dict[str, Any]:
    """
    Executes environment diagnostic checks adapted from career-ops.
    Separates required runtime dependencies from dev dependencies and optional compilers.
    """
    import shutil
    py_ver = sys.version_info
    py_ok = (py_ver.major == 3 and py_ver.minor >= 11) or py_ver.major > 3

    # Required runtime dependencies
    runtime_deps = {}
    for mod in ["pypdfium2", "pdfplumber"]:
        try:
            __import__(mod)
            runtime_deps[mod] = True
        except ImportError:
            runtime_deps[mod] = False

    # Dev/test dependencies
    dev_deps = {}
    for mod in ["pytest"]:
        try:
            __import__(mod)
            dev_deps[mod] = True
        except ImportError:
            dev_deps[mod] = False

    # Optional LaTeX compilers
    compilers = {}
    for comp in ["tectonic", "pdflatex", "xelatex", "latexmk"]:
        compilers[comp] = shutil.which(comp) is not None

    # Optional Obsidian CLI accelerator
    obsidian_cli = shutil.which("obsidian") is not None or shutil.which("Obsidian.com") is not None

    network_ok = None
    if check_network:
        try:
            import urllib.request
            with urllib.request.urlopen("https://raw.githubusercontent.com", timeout=5):
                network_ok = True
        except Exception:
            network_ok = False

    runtime_passed = py_ok and all(runtime_deps.values())

    return {
        "python": {
            "version": f"{py_ver.major}.{py_ver.minor}.{py_ver.micro}",
            "version_ok": py_ok
        },
        "runtime_dependencies": runtime_deps,
        "dev_dependencies": dev_deps,
        "compilers": compilers,
        "obsidian_cli": obsidian_cli,
        "network_checked": check_network,
        "network_ok": network_ok,
        "runtime_passed": runtime_passed
    }
```
Add `--doctor` and `--check-network` to `setup_vault.py` argument parser in `main()`:
```python
    parser.add_argument("--doctor", action="store_true", help="Run vault environment diagnostics")
    parser.add_argument("--check-network", action="store_true", help="Check network connectivity in doctor mode")
```
When `--doctor` is passed:
```python
    if args.doctor:
        report = run_doctor_diagnostics(check_network=args.check_network)
        print("\n" + "=" * 60)
        print(" CAREER VAULT ENVIRONMENT DIAGNOSTICS (--doctor)")
        print("=" * 60)
        print(f"Python Version:         {report['python']['version']} ({'OK' if report['python']['version_ok'] else 'FAIL (>= 3.11 required)'})")
        print("\n[RUNTIME DEPENDENCIES]")
        for pkg, ok in report["runtime_dependencies"].items():
            print(f"  - {pkg:<20}: {'[OK]' if ok else '[MISSING]'}")
        print("\n[DEV DEPENDENCIES]")
        for pkg, ok in report["dev_dependencies"].items():
            print(f"  - {pkg:<20}: {'[OK]' if ok else '[OPTIONAL / MISSING]'}")
        print("\n[OPTIONAL COMPILERS]")
        for comp, ok in report["compilers"].items():
            print(f"  - {comp:<20}: {'[AVAILABLE]' if ok else '[NOT FOUND]'}")
        print(f"\nObsidian CLI:           {'[AVAILABLE]' if report['obsidian_cli'] else '[NOT FOUND (Native fallback active)]'}")
        if report["network_checked"]:
            print(f"Network Connectivity:   {'[OK]' if report['network_ok'] else '[OFFLINE]'}")
        print("=" * 60)
        print(f"Status:                 {'PASS' if report['runtime_passed'] else 'FAIL'}\n")
        sys.exit(0 if report["runtime_passed"] else 1)
```

- [ ] **Step 4: Run tests to verify pass**

Run: `py -3.11 -m pytest tests/test_setup_vault.py -v`
Expected: 12 passed (95 passed across suite).

- [ ] **Step 5: Commit changes**

```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(doctor): implement offline-safe vault diagnostics suite with environment-independent dual exit codes"
```

---

### Task 6: Adversarial Drafter-Reviewer Prompt Pattern & Subagent Context Isolation

**Files:**
- Create: `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`
- Modify: `.agents/skills/tailored-cv/SKILL.md`

- [ ] **Step 1: Create `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` with strict subagent context isolation**

Write `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`:

````markdown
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
````

- [ ] **Step 2: Update `.agents/skills/tailored-cv/SKILL.md`**

In `.agents/skills/tailored-cv/SKILL.md`, integrate the Drafter-Reviewer protocol:
Reference `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md`. Document the subagent context isolation requirement, the CLI verification command (`validate_ats.py --jd-file <jd> --background-dir 001-background/`), the grounding subset gate, and the 3-iteration cap.

- [ ] **Step 3: Run full pytest suite across all test files**

Run: `py -3.11 -m pytest tests/ -v`
Expected: 97 passed, 0 failed (79 baseline + 1 licenses + 10 taxonomy + 5 validate_ats + 2 setup_vault = 97 total).

- [ ] **Step 4: Commit changes**

```bash
git add 003-extra/prompts/adversarial-recruiter-reviewer-prompt.md .agents/skills/tailored-cv/SKILL.md
git commit -m "feat(skills): introduce adversarial drafter-reviewer workflow with subagent context isolation"
```

---

## Final Verification & Acceptance Gate

Run full verification suite:
1. **Pytest Suite**:
   ```bash
   py -3.11 -m pytest tests/ -v
   ```
   Must pass 100% (97 passed, 0 failed).
2. **Doctor CLI Execution**:
   ```bash
   python setup_vault.py --doctor
   ```
   Must exit with code 0 and display `Status: PASS`.
3. **Keyword Overlap CLI Execution with Clean JD**:
   Create a sample clean JD file `tests/fixtures/sample_jd.txt` with "Requirements: Python, Docker, PyTorch, SQL."
   ```bash
   python 002-cv/scripts/validate_ats.py 002-cv/template.tex --jd-file tests/fixtures/sample_jd.txt --background-dir 001-background/
   ```
   Must output matched skills, overlap ratio, and confirm grounding.
4. **Master Roadmap Continuity**:
   Ensure `docs/superpowers/plans/2026-10-03-ecosystem-integrations.md` remains intact for subsequent Milestones 2–5.
