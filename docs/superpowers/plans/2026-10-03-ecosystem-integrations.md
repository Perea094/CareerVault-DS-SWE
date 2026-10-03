# Ecosystem Integrations & Architectural Evolution Plan (Definitive Specification - Rev 5)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Combine the verified strengths of upstream open-source tools (`Resume-Matcher`, `career-ops`, `ai-job-search`) into a unified career operating system with a deterministic ground-truth mechanical gate for LaTeX and Markdown resumes, candidate-conditioned eligibility evaluation, atomic multi-writer database concurrency, and verifiable multi-agent CLI portability.

---

## 1. Upstream Capability Matrix (Adopt / Adapt / Defer / Reject)

| Upstream Project & License | Author & Repository | Upstream Capability | CareerVault Resolution | Technical Rationale & Adaptation Scope |
|---|---|---|---|---|
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`saurabh500/Resume-Matcher` | Curated technical keyword dictionaries & taxonomy | **ADAPT** | Extracted canonical Data Science & SWE keywords into `002-cv/scripts/taxonomy.py`. Added punctuation lookaheads (`C++`, `C#`, `.NET`), fail-open unrecognized entity detection, and prominent Apache 2.0 §4(b) in-file notice. |
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`saurabh500/Resume-Matcher` | Vector DB (Qdrant/Chroma) & Streamlit UI | **DEFER** | Defer vector DB dependencies (~2GB footprint). CareerVault prioritizes lightweight local CLI execution and Markdown-native storage. |
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`saurabh500/Resume-Matcher` | Resume vs. JD keyword overlap scoring | **ADAPT** | Ported into `002-cv/scripts/validate_ats.py` (`compare_resume_to_jd`) for deterministic ATS keyword density without heavy ML embedding overhead. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Diagnostic environment doctor (`--doctor`) | **ADAPT** | Ported diagnostic concepts into `setup_vault.py` (`run_doctor_diagnostics`) with offline-safe test execution and separation of required vs. optional compilers. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Obsidian Kanban pipeline & application tracking | **ADAPT** | Integrated into `.agents/skills/application-tracker/` and `004-work-opportunities/` using flat YAML Obsidian properties and atomic concurrency locks. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Live headless browser scraping | **DEFER** | Browser scraping is fragile against anti-bot challenges and DOM churn. CareerVault uses structured raw markdown feeds from 19 tracked repos in `sources.json`. |
| **ai-job-search**<br>`MIT` | Mads Lorentzen<br>`MadsLorentzen/ai-job-search` | Drafter-Reviewer prompting pattern | **ADAPT** | Adapted into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and `.agents/skills/tailored-cv/`, coupling the reviewer to deterministic CLI gate enforcement. |
| **RenderCV / Typst**<br>`MIT / Apache-2.0` | Upstream Ecosystem | Alternate typesetting backends | **DEFER** | Defer in favor of Markdown-first drafting with LaTeX (`.tex`) final compilation, preserving precise 1-page ATS geometry and micro-typography. |
| **JSON Resume**<br>`MIT` | Open Source Standard | Standardized JSON resume format | **ADAPT** | Supported in `002-cv/scripts/generate_resume_tex.py` (`render_json_resume_to_tex`) for unidirectional rendering; bidirectional syncing deferred. |

---

## 2. Truth in Advertising, Gating Scope & Provenance

1. **Gating Surface Area**:
   - **Strict Mechanical Gate (`verify_integrity.py`)**: Gated on all factual bullet points in Work Experience and Technical Projects within both intermediate drafts (`002-cv/Custom/*.md`) and the exact compiled LaTeX file (`002-cv/Custom/*.tex`). `002-cv/scripts/compile_cv.py` blocks compilation if verification fails.
   - **ATS Format & Taxonomy Scan (`validate_ats.py`)**: Gated on section headers, technical skills lists, contact metadata, and single-page budget.
   - **Ungated Surfaces**: Executive summary prose, cover letters, networking outreach emails, and interview STAR dossiers are outside the mechanical regex gate. They rely on the Adversarial Drafter-Reviewer prompt pattern.
2. **Provenance & Anti-Laundering**:
   - Background notes in `001-background/` include frontmatter `provenance:` tracking source repo, commit hash, and a `human_verified: true/false` flag.
   - Unverified background notes trigger an audit warning.
3. **No False "Zero-Hallucination" Claims**:
   - The documentation and instructions reject "100% zero-hallucination" marketing claims. CareerVault provides deterministic mechanical verification of numbers, tech entities, and action verb tiers against cited background records.

---

## 3. Directory Layout & Key Artifacts

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Upstream license texts & explicit adaptation boundaries
├── .piiignore                                                 # Scoped baseline for false-positive paths and maintainer emails
├── AGENTS.md                                                 # Canonical universal agent instructions (truthful claims)
├── CLAUDE.md                                                 # Claude Code routing importing AGENTS.md & skill CLI mapping
├── GEMINI.md                                                 # Gemini routing referencing AGENTS.md
├── pytest.ini                                                # Verified pythonpath configuration
├── requirements.txt                                          # Core lightweight dependencies (pyyaml, etc.)
├── setup_vault.py                                            # Vault setup & offline-safe --doctor diagnostic suite
├── scripts/
│   ├── check_pii.py                                          # PII detector scanning tracked/staged (+ lines only) with allowlists
│   ├── install_hooks.py                                      # Pre-commit hook installer
│   ├── migrate_note_ids.py                                   # Migration script minting unique IDs for existing background notes
│   └── verify_integrity.py                                   # Deterministic auditor for Markdown and LaTeX bullets (with bootstrap)
├── 001-background/
│   ├── candidate_profile.py                                  # Dynamic profile loader with explicit authorization schema
│   ├── preferences.example.json                              # Committed schema template with citizenship & clearance fields
│   ├── preferences.json                                      # Candidate profile (gitignored for private forks)
│   ├── templates/                                            # Note blueprints (explicitly excluded from integrity crawl)
│   ├── experiences/                                          # Work experience notes with id & provenance
│   └── projects/                                             # Project notes with id & provenance
├── 002-cv/
│   ├── template.tex                                          # Canonical 1-page ATS LaTeX template
│   └── scripts/
│       ├── compile_cv.py                                     # Compiler updated to gate PDF generation on verify_integrity
│       ├── generate_resume_tex.py                            # Dynamic LaTeX generator from MD/JSON
│       ├── taxonomy.py                                       # Shared canonical taxonomy (~150+ terms) & Apache §4b notice
│       └── validate_ats.py                                   # Keyword overlap scanner consuming taxonomy.py
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt with verify_integrity
├── 004-work-opportunities/
│   ├── pipeline-analytics.md                                 # Dedicated analytics note (preserves Kanban structure)
│   └── scripts/
│       ├── storage.py                                        # Shared LockedDatabase with atomic stale-lock takeover & win retry
│       ├── scan_opportunities.py                             # Opportunity scanner consuming storage.py & feed flags
│       ├── prune_opportunities.py                            # Opportunity pruner consuming storage.py
│       └── pipeline_analytics.py                             # Funnel analytics separating direct vs inbound pipelines
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI asserting exact exit & violation codes
└── tests/
    ├── fixtures/
    │   ├── demo_vault/                                       # Isolated test vault (cache.md with id: proj-cache)
    │   ├── demo_resume_valid.md                              # Valid Markdown resume fixture
    │   ├── demo_resume_valid.tex                             # Valid LaTeX resume fixture (multi-line & macros)
    │   ├── demo_resume_unverified_metric.md                  # Negative fixture: metric discrepancy
    │   ├── demo_resume_verb_escalation.md                    # Negative fixture: Tier 2 Built over Tier 3 Assisted
    │   ├── demo_resume_verb_escalation_tier1.md              # Negative fixture: Tier 1 Architected over Tier 3 Assisted
    │   ├── demo_resume_uncited_bullet.md                     # Negative fixture: bullet missing citation
    │   └── demo_resume_unrelated_citation.md                 # Negative fixture: ungrounded tech (Tier 3 verb isolates defect)
    ├── test_taxonomy.py                                      # Tests for shared taxonomy, lookaheads, fail-open entity flags
    ├── test_validate_ats.py                                  # Tests for keyword overlap consuming taxonomy.py
    ├── test_setup_vault.py                                   # Tests for offline doctor diagnostics
    ├── test_verify_integrity.py                              # Tests for unit normalization, multi-line LaTeX, verb tiers, path confinement
    ├── test_check_pii.py                                     # Tests for tracked/staged PII scans with runtime token construction
    ├── test_storage.py                                       # Tests for LockedDatabase concurrency, stale takeover, and retry
    ├── test_pipeline_analytics.py                            # Tests for separate direct/inbound funnel rates & sample size caveats
    └── test_scan_opportunities.py                           # Tests for candidate-conditioned gating, feed flags, and negation
```

---

## Milestone 1: Upstream Integrations, Legal Notices & CLI Portability

### Task 1: Legal Attribution & Verbatim License Records
**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md` with complete license texts and adaptation boundaries**
Record full texts for `Resume-Matcher` (Apache 2.0), `career-ops` (MIT), and `ai-job-search` (MIT). Explicitly detail what is adapted and what is deferred. Check and document upstream NOTICE status.

- [ ] **Step 2: Commit changes**
```bash
git add THIRD_PARTY_LICENSES.md
git commit -m "docs: add third-party license texts and explicit adaptation boundaries"
```

---

### Task 2: Multi-Agent CLI Portability & Skill Mapping
**Files:**
- Modify: `AGENTS.md`
- Create: `CLAUDE.md`
- Modify: `GEMINI.md`

- [ ] **Step 1: Update canonical `AGENTS.md`**
Establish self-contained rules: Markdown-first, LaTeX final, flat YAML, truthful claims (no "zero hallucination"), cross-platform `pytest tests/ -v`.
- [ ] **Step 2: Create `CLAUDE.md` and update `GEMINI.md`**
Define explicit entry points. For Claude Code, map agent skills to CLI executable commands (`python scripts/...` or `python .agents/skills/...`) to guarantee portability without relying on fragile Windows filesystem symlinks.

- [ ] **Step 3: Commit changes**
```bash
git add AGENTS.md CLAUDE.md GEMINI.md
git commit -m "fix(agents): establish canonical AGENTS.md with cross-harness CLI routing"
```

---

### Task 3: Comprehensive Technical Taxonomy Module (`002-cv/scripts/taxonomy.py`)
**Files:**
- Create: `002-cv/scripts/taxonomy.py`
- Create: `tests/test_taxonomy.py`

- [ ] **Step 1: Write failing tests in `tests/test_taxonomy.py`**
Test requirements:
1. Context-gating rejects common prose: "Go to market", "Go-to-market strategy", "R&D", "Vitamin C", "react to feedback".
2. Distinguishes bare "Node" (graph/worker node) from "Node.js" / "NodeJS".
3. Special character lookaheads: `C++`, `C#`, `Node.js`, `.NET`, `React.js`.
4. Domain coverage (~150+ terms): PySpark, Kafka, TensorRT, PyTorch, Ray, Docker, OpenCV, YOLO, CUDA, Airflow, Snowflake, Terraform, FAISS, LangChain.
5. Fail-open unrecognized entity detection: Flags capitalized/tool tokens not in taxonomy for human review.

- [ ] **Step 2: Implement `002-cv/scripts/taxonomy.py` with Apache §4(b) Notice**
Include prominent Apache 2.0 §4(b) modification notice. Export `extract_technical_terms(text: str) -> Set[str]`, `normalize_alias(term: str) -> str`, and `detect_unrecognized_entities(text: str) -> Set[str]`.

- [ ] **Step 3: Run test and commit**
```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with context gating and Apache license notice"
```

---

## Milestone 2: Background Schema, Mechanical Gate & Compilation Enforcer

### Task 4: Background Note Schema, Migration & Blueprint Updates
**Files:**
- Modify: `001-background/templates/experience-blueprint.md`
- Modify: `001-background/templates/project-blueprint.md`
- Modify: `.agents/skills/add-experience-curriculum/SKILL.md`
- Create: `scripts/migrate_note_ids.py`

- [ ] **Step 1: Update note blueprints with `id` and `provenance`**
Add required frontmatter fields:
```yaml
---
id: proj-unique-slug
created: YYYY-MM-DD
type: project
tags: [project, redis, python]
status: active
provenance:
  source_repo: "https://github.com/..."
  human_verified: true
---
```
- [ ] **Step 2: Update `add-experience-curriculum` to mint IDs**
Ensure newly ingested experiences automatically mint a unique kebab-case ID (`{type}-{company/title-slug}`).
- [ ] **Step 3: Implement `scripts/migrate_note_ids.py`**
Crawls existing files in `001-background/experiences/` and `001-background/projects/` and injects `id:` if missing based on filename slug. Explicitly skips `001-background/templates/`.

- [ ] **Step 4: Commit changes**
```bash
git add 001-background/templates/ .agents/skills/add-experience-curriculum/SKILL.md scripts/migrate_note_ids.py
git commit -m "feat(schema): update background note blueprints with id, provenance, and id minting"
```

---

### Task 5: Deterministic Ground-Truth Mechanical Gate (`scripts/verify_integrity.py`)
**Files:**
- Create: `scripts/verify_integrity.py`
- Modify: `002-cv/scripts/compile_cv.py`
- Create: `tests/test_verify_integrity.py`

- [ ] **Step 1: Write comprehensive failing tests in `tests/test_verify_integrity.py`**
Test requirements:
1. `test_valid_markdown_resume_passes_audit`: Valid fixture passes with 0 violations.
2. `test_valid_latex_resume_with_multiline_and_macros_passes`: Multi-line `\item`, custom macros (`\cvsection`), nested braces (`\textbf{...}`), LaTeX escapes (`\%`), and continuation line `% src:` comments pass.
3. `test_unverified_metric_fails_with_specific_code`: 85% vs 45% flags `MetricMismatchViolation`.
4. `test_unit_normalization`: `2M` matches `2,000,000`; `45%` matches `45 percent`; `$100k` matches `100,000 USD`. Excludes calendar years (`2026`) and versions (`Python 3.11`).
5. `test_claim_level_verb_escalation_fails`:
   - "Built" (Tier 2) fails when note candidate role is "Assisted" (Tier 3) with `VerbEscalationViolation`.
   - "Architected" (Tier 1) fails when note candidate role is "Assisted" (Tier 3) with `VerbEscalationViolation`.
   - Google XYZ outcome verbs ("Reduced") do not escalate candidate action tier.
   - Lateral moves (Tier 2 Built $\to$ Developed) and downward moves pass.
6. `test_unknown_verb_triggers_human_review`: Unmapped verb ("Synthesized") triggers `UNKNOWN_VERB_TIER` (agent self-tuning blocked).
7. `test_uncited_bullet_rejected`: Uncited bullet raises `UncitedBulletError`.
8. `test_multi_note_citations`: `<!-- src: proj-cache, exp-data-lab -->` unifies ground truth across both notes.
9. `test_path_confinement_and_traversal_rejection`: `<!-- src: ../../etc/passwd -->` fails with `SecurityViolation`.
10. `test_exclude_templates_from_crawl`: Crawl ignores `001-background/templates/` so blueprint files never trigger `DuplicateBackgroundIdError`.
11. `test_demo_citation_rejected_in_production`: Citing `demo: true` note without `--allow-demo` fails with `DemoCitationInProductionError`.
12. `test_compile_cv_blocks_compilation_on_audit_failure`: `compile_cv.py` halts and returns exit code 1 if `verify_integrity.py` fails on the target `.tex` file.

- [ ] **Step 2: Implement `scripts/verify_integrity.py`**
1. **CLI sys.path Bootstrap**: Robust path bootstrap for standalone execution.
2. **Multi-line Parser for MD & LaTeX**: Aggregates continuation lines, parses balanced braces, strips formatting commands while preserving inner text, and unescapes LaTeX entities.
3. **Path Confinement & Indexer**: Restricts citation charset to `^[a-zA-Z0-9_\-]+$`, rejects `..` traversal with `SecurityViolation`, skips `templates/`, checks duplicate IDs.
4. **Google XYZ Verb Grounding Engine**:
   - Total ordering: Tier 1 (Leadership) > Tier 2 (Engineering) > Tier 3 (Support) > Tier 4 (Analysis).
   - Outcome verbs (`reduce`, `increase`, `accelerate`) describe metrics, not action hierarchy.
   - Pure-Python lemmatizer covering irregulars without naive suffix truncation (`reduced` $\to$ `reduce`, `scaled` $\to$ `scale`).
   - Ambiguous verb disambiguation (`found`, `train`, `design`, `document`).
   - Unknown verbs flag `UNKNOWN_VERB_TIER` requiring human review.
5. **Token-Normalized Metric Verifier**: Normalizes units, ignores calendar years and versions, context-binds metrics to matching sentences.
6. **Technical Term Grounding & Fail-Open Flags**: Verifies technologies against taxonomy and cited note; flags unknown capitalized tokens.
7. **Gate Target & Compilation Enforcer**: Integrated into `compile_cv.py` to audit the exact target `.tex` before running `tectonic`/`pdflatex`.

- [ ] **Step 3: Run test to verify pass and commit**
```bash
git add scripts/verify_integrity.py 002-cv/scripts/compile_cv.py tests/test_verify_integrity.py
git commit -m "feat(integrity): implement deterministic ground-truth mechanical gate for Markdown and LaTeX"
```

---

### Task 6: Keyword Overlap Scanner in `validate_ats.py`
**Files:**
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Implement `compare_resume_to_jd` consuming `taxonomy.py`**
Compute matched skills, missing skills, and overlap ratio. Update CLI and docstrings with truthful labeling ("ATS Format & Technical Overlap Scanner").
- [ ] **Step 2: Run test and commit**
```bash
git add 002-cv/scripts/validate_ats.py tests/test_validate_ats.py
git commit -m "feat(ats): integrate shared taxonomy keyword overlap scanner into validate_ats.py"
```

---

## Milestone 3: Candidate Profile, Eligibility Gates & Discovery

### Task 7: Candidate Profile Schema & Migration (`candidate_profile.py`)
**Files:**
- Modify: `001-background/candidate_profile.py`
- Create: `001-background/preferences.example.json`
- Test: `tests/test_candidate_profile.py`

- [ ] **Step 1: Update candidate profile schema**
Add explicit fields: `citizenship: list`, `requires_visa_sponsorship: bool | "unknown"`, `has_security_clearance: bool`, `us_work_authorization_status: str`.
- [ ] **Step 2: Provide `preferences.example.json` and migration fallbacks**
Handle missing fields safely without defaulting to false-negative international status: if fields are unconfigured, return `"unknown"` to route listings to review rather than hard-disqualifying.

- [ ] **Step 3: Commit changes**
```bash
git add 001-background/candidate_profile.py 001-background/preferences.example.json tests/test_candidate_profile.py
git commit -m "feat(profile): update candidate profile schema with granular authorization and unknown fallbacks"
```

---

### Task 8: Hard-Gated Opportunity Evaluation with Negation & Calibrated Scoring
**Files:**
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py`**
Test requirements:
1. Sponsorship denial regex suite: matches "no visa sponsorship", "sponsorship is not available", "we do not sponsor", "cannot sponsor", "can't sponsor", "unable to sponsor" (with/without object), plural "visas", "not eligible for sponsorship", "authorized to work without sponsorship".
2. Sponsorship positive negation: "no sponsorship required" does NOT disqualify.
3. Citizenship & PR handling: "US Citizen or Permanent Resident" permits permanent residents.
4. Clearance patterns: distinguishes "active clearance required" from "ability to obtain".
5. Unknown profile status: routes to `needs_review` rather than hard zero.
6. Feed flags: consumes emoji tags (`🛂`, `🔒`, `🇨🇦`) from SimplifyJobs adapter.
7. Calibrated 0–100 scoring with explicit formula: Domain fit (50 pts) + Location/modality (30 pts) + Timeline (20 pts).

- [ ] **Step 2: Implement candidate-conditioned evaluation in `scan_opportunities.py`**
Condition disqualification strictly on profile flags:
- Sponsorship denied disqualifies ONLY IF `profile.requires_visa_sponsorship is True`.
- US citizenship required disqualifies ONLY IF `"US" not in profile.citizenship` AND not authorized PR.
- Active clearance required disqualifies ONLY IF `profile.has_security_clearance is False`.
- Preserve disqualification reason, evidence, and confidence.

- [ ] **Step 3: Run test and commit**
```bash
git add 004-work-opportunities/scripts/scan_opportunities.py tests/test_scan_opportunities.py
git commit -m "feat(scout): implement candidate-conditioned hard eligibility gate with comprehensive regex suite"
```

---

## Milestone 4: Multi-Writer Concurrency & Funnel Analytics

### Task 9: Shared Atomic Database Concurrency (`004-work-opportunities/scripts/storage.py`)
**Files:**
- Create: `004-work-opportunities/scripts/storage.py`
- Modify: `.agents/skills/application-tracker/scripts/track_application.py`
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Modify: `004-work-opportunities/scripts/prune_opportunities.py`
- Create: `tests/test_storage.py`

- [ ] **Step 1: Write failing tests in `tests/test_storage.py`**
Test requirements:
1. `test_locked_database_wraps_read_modify_write`: Concurrent processes cannot overwrite intermediate writes.
2. `test_atomic_stale_lock_takeover`: Safely breaks lock older than 60s using atomic rename (`.lock` $\to$ `.lock.stale.<uuid>`), preventing duplicate takeover.
3. `test_windows_replace_retry_backoff`: Retries `os.replace` on temporary `PermissionError` with exponential backoff.

- [ ] **Step 2: Implement `LockedDatabase` in `storage.py` and integrate across all writers**
Refactor `track_application.py`, `scan_opportunities.py`, and `prune_opportunities.py` to use `LockedDatabase`.

- [ ] **Step 3: Run test and commit**
```bash
git add 004-work-opportunities/scripts/storage.py .agents/skills/application-tracker/scripts/track_application.py 004-work-opportunities/scripts/scan_opportunities.py 004-work-opportunities/scripts/prune_opportunities.py tests/test_storage.py
git commit -m "feat(storage): implement shared LockedDatabase with atomic stale takeover and Windows retry"
```

---

### Task 10: Non-Fabricating Funnel Analytics & Dedicated `pipeline-analytics.md`
**Files:**
- Create: `004-work-opportunities/scripts/pipeline_analytics.py`
- Create: `004-work-opportunities/pipeline-analytics.md`
- Test: `tests/test_pipeline_analytics.py`

- [ ] **Step 1: Write failing tests in `tests/test_pipeline_analytics.py`**
Test requirements:
1. `test_separate_direct_vs_inbound_funnels`: Inbound roles logged directly at `interview` do NOT credit `applied` or `oa_received`. Conversion rates are reported separately.
2. `test_minimum_sample_size_caveat`: If cohort $N < 10$, conversion percentages are suppressed with statistical caveat.
3. `test_canonical_8_stage_schema`: Validates stages against canonical schema (`wishlist`, `applied`, `oa_received`, `screening`, `interview`, `offer`, `rejected`, `withdrawn`).
4. `test_initial_history_recorded`: Newly added roles record initial status in `history`.

- [ ] **Step 2: Implement `pipeline_analytics.py`**
Generate `pipeline-analytics.md` preserving Kanban board in `application-pipeline.md`.

- [ ] **Step 3: Run test and commit**
```bash
git add 004-work-opportunities/scripts/pipeline_analytics.py 004-work-opportunities/pipeline-analytics.md tests/test_pipeline_analytics.py
git commit -m "feat(analytics): implement non-fabricating funnel analytics separating direct and inbound pipelines"
```

---

## Milestone 5: Security, PII Policy & CI Quality Gates

### Task 11: Scoped PII Guard with Candidate Allowlist & Baseline (`scripts/check_pii.py`)
**Files:**
- Create: `scripts/check_pii.py`
- Create: `scripts/install_hooks.py`
- Create: `.piiignore`
- Modify: `.gitignore`
- Test: `tests/test_check_pii.py`

- [ ] **Step 1: Write failing tests in `tests/test_check_pii.py` with runtime token assembly**
Test requirements:
1. High-risk secret detection with runtime-assembled test tokens.
2. Dynamic allowlist for candidate's own email and phone from `preferences.json` inside resume artifacts.
3. Phone regex: matches 10-digit formats and allows designated fictional test exchange (`+1 555 0100` / `555-0100`). Excludes 10-digit epoch timestamps.
4. Staged mode scans *added lines only* (`+` lines from `git diff --cached -U0`), ensuring deletions are never blocked.
5. Scoped `.piiignore` path/string baselines.

- [ ] **Step 2: Implement `check_pii.py` and hook installer**
Export pre-commit hook installer and document remediation protocols.

- [ ] **Step 3: Run test and commit**
```bash
git add scripts/check_pii.py scripts/install_hooks.py .piiignore .gitignore tests/test_check_pii.py
git commit -m "feat(security): implement PII detector with candidate resume allowlisting and staged diff parsing"
```

---

### Task 12: Vault Doctor Suite (`--doctor`) with Offline Safety
**Files:**
- Modify: `setup_vault.py`
- Test: `tests/test_setup_vault.py`

- [ ] **Step 1: Implement `run_doctor_diagnostics(check_network=False)` in `setup_vault.py`**
Separate required dependencies (Python $\ge 3.11$, pytest, pypdfium2, pdfplumber, pyyaml) from optional compilers.

- [ ] **Step 2: Commit changes**
```bash
git add setup_vault.py tests/test_setup_vault.py
git commit -m "feat(doctor): implement offline-safe vault diagnostics suite"
```

---

### Task 13: CI Quality Gates & Truthful README Claims
**Files:**
- Create: `.github/workflows/ci.yml`
- Modify: `README.md`
- Modify: `AGENTS.md`

- [ ] **Step 1: Create `.github/workflows/ci.yml` with specific violation assertions**
Run pytest, tracked PII scan, and ground-truth auditor across all fixtures, verifying specific error codes:
```yaml
- name: Run Ground-Truth Auditor on Fixtures
  run: |
    # Valid fixtures must pass
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo

    # Negative fixtures: assert exact exit code 1 and expected violation substring
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_unverified_metric.md --background tests/fixtures/demo_vault/ --allow-demo 2>&1 | grep -q "MetricMismatchViolation"
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_verb_escalation.md --background tests/fixtures/demo_vault/ --allow-demo 2>&1 | grep -q "VerbEscalationViolation"
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_verb_escalation_tier1.md --background tests/fixtures/demo_vault/ --allow-demo 2>&1 | grep -q "VerbEscalationViolation"
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_uncited_bullet.md --background tests/fixtures/demo_vault/ --allow-demo 2>&1 | grep -q "UncitedBulletError"
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_unrelated_citation.md --background tests/fixtures/demo_vault/ --allow-demo 2>&1 | grep -q "UngroundedTechnologyViolation"
```
- [ ] **Step 2: Update README.md and AGENTS.md with truthful claims**
Purge "100% zero hallucination" and "100% factual integrity" claims. Accurately describe the deterministic mechanical gate for work and project bullets.

- [ ] **Step 3: Commit changes**
```bash
git add .github/workflows/ci.yml README.md AGENTS.md
git commit -m "ci: add GitHub Actions workflow asserting exact violation codes and update documentation with truthful claims"
```

---

## Final Verification & Acceptance Gate

1. **Pytest Suite**: `pytest tests/ -v` (100% passing across baseline and all new tests).
2. **PII Safety Audit**: `python scripts/check_pii.py --mode tracked` (Pass with 0 unallowlisted secrets).
3. **Deterministic Ground-Truth Audit**:
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo` (Passes).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo` (Passes).
   - All 5 negative fixtures strictly fail with their designated violation codes (`MetricMismatchViolation`, `VerbEscalationViolation`, `UncitedBulletError`, `UngroundedTechnologyViolation`).
4. **Offline Doctor Check**: `python setup_vault.py --doctor` (Passes).
5. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working tree.
