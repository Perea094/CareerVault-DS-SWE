# Ecosystem Integrations & Architectural Evolution Plan (Definitive Specification - Rev 7)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Combine the verified strengths of upstream open-source tools (`srbhr/Resume-Matcher`, `santifer/career-ops`, `MadsLorentzen/ai-job-search`) into a unified career operating system with a deterministic ground-truth mechanical gate for LaTeX and Markdown resumes, cryptographic note attestation, candidate-conditioned eligibility evaluation, atomic database concurrency, and verifiable multi-agent CLI portability.

---

## 1. Upstream Capability Matrix (Adopt / Adapt / Defer / Reject)

| Upstream Project & License | Author & Repository | Upstream Capability | CareerVault Resolution | Technical Rationale & Adaptation Scope |
|---|---|---|---|---|
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`srbhr/Resume-Matcher` | Curated technical keyword dictionaries & taxonomy | **ADAPT** | Extract canonical Data Science & SWE keywords into `002-cv/scripts/taxonomy.py`. Add punctuation lookaheads (`C++`, `C#`, `.NET`), context gating for short names (`Go`, `R`, `C`), fail-open entity detection, and prominent Apache 2.0 §4(b) in-file notice. |
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`srbhr/Resume-Matcher` | Vector DB (Qdrant/Chroma) & Streamlit UI | **DEFER** | Defer vector DB dependencies (~2GB footprint). CareerVault prioritizes lightweight local CLI execution and Markdown-native storage. |
| **Resume-Matcher**<br>`Apache-2.0` | Saurabh Rai<br>`srbhr/Resume-Matcher` | Resume vs. JD keyword overlap scoring | **ADAPT** | Port into `002-cv/scripts/validate_ats.py` (`compare_resume_to_jd`) for deterministic ATS keyword density without heavy ML embedding overhead. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Diagnostic environment doctor (`--doctor`) | **ADAPT** | Port diagnostic concepts into `setup_vault.py` (`run_doctor_diagnostics`) with offline-safe test execution and separation of required vs. optional compilers. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Obsidian Kanban pipeline & application tracking | **ADAPT** | Integrate into `.agents/skills/application-tracker/` and `004-work-opportunities/` using flat YAML Obsidian properties and atomic concurrency locks. |
| **career-ops**<br>`MIT` | Santiago Fernández de Valderrama<br>`santifer/career-ops` | Live headless browser scraping | **DEFER** | Browser scraping is fragile against anti-bot challenges and DOM churn. CareerVault uses structured raw markdown feeds from 19 tracked repos in `sources.json`. |
| **ai-job-search**<br>`MIT` | Mads Lorentzen<br>`MadsLorentzen/ai-job-search` | Drafter-Reviewer prompting pattern | **ADAPT** | Adapt into `003-extra/prompts/adversarial-recruiter-reviewer-prompt.md` and `.agents/skills/tailored-cv/`, coupling the reviewer to deterministic CLI gate enforcement. |
| **RenderCV / Typst**<br>`MIT / Apache-2.0` | Upstream Ecosystem | Alternate typesetting backends | **DEFER** | Defer in favor of Markdown-first drafting with LaTeX (`.tex`) final compilation, preserving precise 1-page ATS geometry and micro-typography. |
| **JSON Resume**<br>`MIT` | Open Source Standard | Standardized JSON resume schema | **DEFER** | Defer bidirectional synchronization to future schema standardization milestones. |

---

## 2. Truth in Advertising, Gating Scope & Content-Hashed Provenance

1. **Gating Surface Area**:
   - **Strict Mechanical Gate (`verify_integrity.py`)**: Gated strictly on all factual bullet points in Work Experience and Technical Projects sections within both intermediate drafts (`002-cv/Custom/*.md`) and the exact compiled LaTeX file (`002-cv/Custom/*.tex`). `002-cv/scripts/compile_cv.py` blocks compilation if verification fails.
   - **ATS Format & Taxonomy Scan (`validate_ats.py`)**: Gated on section headers, technical skills lists, contact metadata, and single-page budget.
   - **Ungated Surfaces**: Executive summary prose, cover letters, networking outreach emails, and interview STAR dossiers are outside the mechanical regex gate. They rely on the Adversarial Drafter-Reviewer prompt pattern.
2. **Cryptographic Attestation & Flat YAML Compliance**:
   - Background notes in `001-background/` MUST use strictly flat YAML properties (no nested dictionaries) to guarantee full Obsidian property compatibility:
     ```yaml
     ---
     id: exp-cloud-corp-2026
     created: 2026-10-03
     type: experience
     tags: [experience, swe, ml]
     status: active
     provenance_source: "https://github.com/example/repo"
     provenance_commit: "a1b2c3d"
     human_verified: false
     attestation_hash: ""
     ---
     ```
   - Blueprints default `human_verified: false` and `attestation_hash: ""`.
   - **Human Attestation Workflow**: Candidate runs `python scripts/attest_notes.py [--file <path> | --all]` which computes a SHA-256 digest of the Markdown body (excluding frontmatter), writing `human_verified: true` and `attestation_hash: "<sha256>"`.
   - `verify_integrity.py` re-hashes the cited note body:
     - If `human_verified` is not `true` $\implies$ fails with `UnverifiedSourceViolation`.
     - If current body hash $\ne$ `attestation_hash` $\implies$ fails with `AttestationHashMismatchViolation` (detects background tampering).
3. **No Unverifiable Marketing Claims**:
   - Documentation and instructions reject marketing exaggerations. CareerVault provides deterministic mechanical verification of numbers, tech entities, and action verb tiers against cited background records.
   - CI enforces zero occurrences of marketing phrases across all agent-facing documentation and skill prompts.

---

## 3. Directory Layout & Key Artifacts

```
CareerVault-DS-SWE/
├── THIRD_PARTY_LICENSES.md                                    # Upstream license texts & explicit adaptation boundaries
├── .piiignore                                                 # Scoped baseline for exact literal false positives
├── AGENTS.md                                                 # Canonical universal agent instructions (truthful claims)
├── CLAUDE.md                                                 # Claude Code routing importing AGENTS.md & skill CLI mapping
├── GEMINI.md                                                 # Gemini routing referencing AGENTS.md
├── pytest.ini                                                # Verified pythonpath configuration
├── requirements.txt                                          # Core lightweight dependencies (pyyaml added)
├── setup_vault.py                                            # Vault setup & offline-safe --doctor diagnostic suite
├── scripts/
│   ├── check_pii.py                                          # PII detector scanning tracked/staged with pattern-scoped exemptions
│   ├── install_hooks.py                                      # Pre-commit hook installer
│   ├── attest_notes.py                                       # Human attestation CLI computing SHA-256 body hashes
│   ├── migrate_note_ids.py                                   # Migration script minting unique {type}-{slug} IDs with .bak backup
│   └── verify_integrity.py                                   # Deterministic auditor for Markdown and LaTeX bullets (with bootstrap)
├── 001-background/
│   ├── candidate_profile.py                                  # Dynamic profile loader with explicit authorization schema
│   ├── preferences.example.json                              # Committed schema template with citizenship & clearance fields
│   ├── preferences.json                                      # Candidate profile (gitignored for private forks)
│   ├── custom_verbs.json                                     # Sanctioned user-approved verb tier extensions
│   ├── templates/                                            # Note blueprints (explicitly excluded from integrity crawl)
│   ├── experiences/                                          # Work experience notes with id & attestation
│   └── projects/                                             # Project notes with id & attestation
├── 002-cv/
│   ├── template.tex                                          # Canonical 1-page ATS LaTeX template
│   └── scripts/
│       ├── compile_cv.py                                     # Compiler updated to gate PDF generation on verify_integrity
│       ├── generate_resume_tex.py                            # Dynamic LaTeX generator with MD->TeX citation propagation & drift check
│       ├── taxonomy.py                                       # Shared canonical taxonomy (~150+ terms) & Apache §4b notice
│       └── validate_ats.py                                   # Keyword overlap scanner consuming taxonomy.py
├── 003-extra/
│   └── prompts/
│       └── adversarial-recruiter-reviewer-prompt.md          # 2-agent Drafter-Reviewer prompt with verify_integrity
├── 004-work-opportunities/
│   ├── pipeline-analytics.md                                 # Dedicated analytics note (preserves Kanban structure)
│   └── scripts/
│       ├── storage.py                                        # Shared LockedDatabase with atomic takeover & optimistic version fencing
│       ├── scan_opportunities.py                             # Opportunity scanner consuming storage.py & feed flags
│       ├── prune_opportunities.py                            # Opportunity pruner consuming storage.py
│       └── pipeline_analytics.py                             # Funnel analytics separating direct vs inbound pipelines
├── .github/
│   └── workflows/
│       └── ci.yml                                            # Automated CI asserting exact exit & violation codes with pipefail
└── tests/
    ├── fixtures/
    │   ├── demo_vault/                                       # Valid vault root (clean, single valid cache.md note)
    │   │   └── projects/
    │   │       └── cache.md                                  # Valid note (Redis, 45% latency, 2M requests, Assisted, attested)
    │   ├── dup_vault/                                        # Isolated root for duplicate ID testing
    │   │   ├── cache.md                                      # Note with id: proj-cache
    │   │   └── cache_dup.md                                  # Duplicate note with id: proj-cache
    │   ├── template_vault/                                   # Isolated root for template exclusion testing
    │   │   └── templates/
    │   │       └── template_dummy.md                         # Template with id: proj-template (tests ignore rule)
    │   ├── demo_resume_valid.md                              # Valid Markdown resume fixture
    │   ├── demo_resume_valid.tex                             # Valid LaTeX resume fixture (multi-line & macros)
    │   ├── demo_resume_unverified_metric.md                  # Negative fixture: metric discrepancy (85% vs 45%)
    │   ├── demo_resume_metric_unbound.md                     # Negative fixture: metric context mismatch (coverage vs latency)
    │   ├── demo_resume_metric_paraphrase.md                  # Positive fixture: metric synonym paraphrase ("response time" -> latency)
    │   ├── demo_resume_verb_escalation.md                    # Negative fixture: Tier 2 Built over Tier 3 Assisted
    │   ├── demo_resume_verb_escalation_tier1.md              # Negative fixture: Tier 1 Architected over Tier 3 Assisted
    │   ├── demo_resume_uncited_bullet.md                     # Negative fixture: bullet missing citation
    │   ├── demo_resume_unrelated_citation.md                 # Negative fixture: ungrounded tech (Tier 3 verb isolates defect)
    │   └── demo_resume_traversal_citation.md                 # Negative fixture: path traversal attempt (../../secret.md)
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

## Milestone 0: Baseline Verification, Environment & Isolated Test Fixtures

### Task 0: Baseline Test Verification, Pytest Configuration & Isolated Test Fixtures
**Files:**
- Create: `pytest.ini`
- Modify: `requirements.txt`
- Create: `tests/fixtures/demo_vault/projects/cache.md`
- Create: `tests/fixtures/dup_vault/cache.md`
- Create: `tests/fixtures/dup_vault/cache_dup.md`
- Create: `tests/fixtures/template_vault/templates/template_dummy.md`
- Create: `tests/fixtures/demo_resume_valid.md`
- Create: `tests/fixtures/demo_resume_valid.tex`
- Create: `tests/fixtures/demo_resume_unverified_metric.md`
- Create: `tests/fixtures/demo_resume_metric_unbound.md`
- Create: `tests/fixtures/demo_resume_metric_paraphrase.md`
- Create: `tests/fixtures/demo_resume_verb_escalation.md`
- Create: `tests/fixtures/demo_resume_verb_escalation_tier1.md`
- Create: `tests/fixtures/demo_resume_uncited_bullet.md`
- Create: `tests/fixtures/demo_resume_unrelated_citation.md`
- Create: `tests/fixtures/demo_resume_traversal_citation.md`

- [ ] **Step 1: Verify 79 baseline tests pass and create `pytest.ini`**
Run: `pytest tests/ -v` (or `py -3.11 -m pytest tests/ -v`). Verify 79 pass.
Inspect root directory; ensure no conflicting `pythonpath` exists.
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
In `requirements.txt`, append `pyyaml>=6.0`.

- [ ] **Step 2: Create isolated static test fixtures in separate fixture roots**
1. Valid vault root `tests/fixtures/demo_vault/projects/cache.md`:
   - Contains candidate role: "Assisted with benchmarking...", outcome: "Reduced query latency by 45% across 2,000,000 requests."
   - Flat YAML frontmatter with `human_verified: true` and verified `attestation_hash`.
2. Duplicate vault root `tests/fixtures/dup_vault/`:
   - Contains `cache.md` and `cache_dup.md`, both with `id: proj-cache` (used strictly for duplicate ID testing).
3. Template vault root `tests/fixtures/template_vault/`:
   - Contains `templates/template_dummy.md` with `id: proj-template` (used strictly for template crawl exclusion testing).
4. Resume fixtures:
   - Valid MD & LaTeX fixtures (`demo_resume_valid.md`, `demo_resume_valid.tex`).
   - Discrepancy fixtures (`demo_resume_unverified_metric.md` claiming 85% vs 45%).
   - Context-binding fixtures (`demo_resume_metric_unbound.md` claiming 45% test coverage vs query latency).
   - Valid paraphrase fixture (`demo_resume_metric_paraphrase.md` claiming 45% response time vs query latency).
   - Verb escalation fixtures (`demo_resume_verb_escalation.md` claiming Tier 2 Built, `demo_resume_verb_escalation_tier1.md` claiming Tier 1 Architected).
   - Syntax & Security fixtures (`demo_resume_uncited_bullet.md`, `demo_resume_unrelated_citation.md` using Tier 3 Assisted with Kubernetes, `demo_resume_traversal_citation.md` using `../../secret.md`).

- [ ] **Step 3: Commit baseline environment & fixtures**
```bash
git add pytest.ini requirements.txt tests/fixtures/
git commit -m "chore(test): configure verified pytest environment and isolated positive/negative fixtures"
```

---

## Milestone 1: Upstream Integrations, Legal Notices & CLI Portability

### Task 1: Legal Attribution & Verbatim License Records
**Files:**
- Create: `THIRD_PARTY_LICENSES.md`

- [ ] **Step 1: Write `THIRD_PARTY_LICENSES.md` with complete license texts and adaptation boundaries**
Record full texts for `Resume-Matcher` (`srbhr/Resume-Matcher`, Apache 2.0), `career-ops` (`santifer/career-ops`, MIT), and `ai-job-search` (`MadsLorentzen/ai-job-search`, MIT). Explicitly detail what is adapted and what is deferred. Check and document upstream NOTICE status.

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
Establish self-contained rules: Markdown-first, LaTeX final, flat YAML, mechanical verification of cited claims (no unverifiable claims), cross-platform `pytest tests/ -v`.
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
4. Delimiter and slash adjacency: `Go/Python`, `Python, Go, Java`, `R programming`, `R language`, `C/C++`.
5. Domain coverage (~150+ terms): PySpark, Kafka, TensorRT, PyTorch, Ray, Docker, OpenCV, YOLO, CUDA, Airflow, Snowflake, Terraform, FAISS, LangChain, Pandas, NumPy, Git, DBT, Linux, Bash.
6. Fail-open unrecognized entity detection: Capitalized tokens inside technical clauses ("using", "with", tool lists) are extracted for warning reports.

- [ ] **Step 2: Implement `002-cv/scripts/taxonomy.py` with Apache §4(b) Notice**
Include prominent Apache 2.0 §4(b) modification notice. Export `extract_technical_terms(text: str) -> Set[str]`, `normalize_alias(term: str) -> str`, and `detect_unrecognized_entities(text: str) -> Set[str]`.

- [ ] **Step 3: Run test and commit**
```bash
git add 002-cv/scripts/taxonomy.py tests/test_taxonomy.py
git commit -m "feat(taxonomy): implement shared technical taxonomy with context gating and Apache license notice"
```

---

## Milestone 2: Background Schema, Attestation, Gate & Compiler Drift Check

### Task 4: Background Note Schema, Migration & Attestation CLI
**Files:**
- Modify: `001-background/templates/experience-blueprint.md`
- Modify: `001-background/templates/project-blueprint.md`
- Modify: `.agents/skills/add-experience-curriculum/SKILL.md`
- Create: `scripts/migrate_note_ids.py`
- Create: `scripts/attest_notes.py`
- Create: `001-background/custom_verbs.json`

- [ ] **Step 1: Update blueprints with flat YAML `id`, `provenance`, and default `human_verified: false`**
```yaml
---
id: proj-unique-slug
created: YYYY-MM-DD
type: project
tags: [project, redis, python]
status: active
provenance_source: "https://github.com/..."
provenance_commit: "a1b2c3d"
human_verified: false
attestation_hash: ""
---
```
- [ ] **Step 2: Update `add-experience-curriculum` to mint `{type}-{slug}` IDs with `human_verified: false`**
Newly ingested notes require candidate attestation before citing in production resumes.
- [ ] **Step 3: Implement `scripts/migrate_note_ids.py`**
Crawls `001-background/experiences/` and `001-background/projects/` and injects `id:` if missing based on `{type}-{slug}`.
- Supports `--dry-run`.
- Creates `.bak` backup before modifying.
- Verifies clean git working tree before execution.
- Checks cross-directory ID collisions.
- Explicitly skips `001-background/templates/`.
- [ ] **Step 4: Implement `scripts/attest_notes.py`**
Candidate runs `python scripts/attest_notes.py [--all | --file <path>]`. Computes SHA-256 of body (excluding frontmatter), writing `human_verified: true` and `attestation_hash: "<hash>"`.
Create empty committed `001-background/custom_verbs.json` (`{}`).

- [ ] **Step 5: Commit changes**
```bash
git add 001-background/templates/ .agents/skills/add-experience-curriculum/SKILL.md scripts/migrate_note_ids.py scripts/attest_notes.py 001-background/custom_verbs.json
git commit -m "feat(schema): implement flat background note schema with cryptographic attestation CLI"
```

---

### Task 5: Deterministic Ground-Truth Mechanical Gate (`scripts/verify_integrity.py`)
**Files:**
- Create: `scripts/verify_integrity.py`
- Modify: `002-cv/scripts/compile_cv.py`
- Create: `tests/test_verify_integrity.py`

- [ ] **Step 1: Write comprehensive failing tests in `tests/test_verify_integrity.py`**
Test requirements:
1. `test_valid_markdown_resume_passes_audit`: Valid fixture against `tests/fixtures/demo_vault/` passes with 0 violations.
2. `test_valid_latex_resume_with_multiline_and_macros_passes`: Multi-line `\item`, custom macros (`\cvsection`), nested braces (`\textbf{...}`), LaTeX escapes (`\%`), and continuation line `% src:` comments pass.
3. `test_unverified_metric_fails_with_specific_code`: 85% vs 45% flags `MetricMismatchViolation`.
4. `test_metric_context_binding`:
   - Note has 45% query latency. Bullet claiming 45% test coverage fails with `MetricContextMismatchViolation`.
   - Bullet claiming 45% response time maps to Latency domain and passes (`test_metric_paraphrase_passes`).
5. `test_claim_level_verb_escalation_fails`:
   - "Built" (Tier 2) fails when note candidate role is "Assisted" (Tier 3) with `VerbEscalationViolation`.
   - "Architected" (Tier 1) fails when note candidate role is "Assisted" (Tier 3) with `VerbEscalationViolation`.
   - Google XYZ outcome verbs ("Reduced") describe metrics, not candidate action tier.
   - Activity class check: Candidate with Tier 4 analysis role cannot escalate to Tier 2 implementation.
   - Lateral moves (Tier 2 Built $\to$ Developed) and downward moves pass.
6. `test_lemmatizer_lexicon_coverage`: Full coverage test testing present, past, participle, and gerund forms across all verbs in lexicon without naive suffix truncation (`reduced` $\to$ `reduce`, `scaled` $\to$ `scale`, `managed` $\to$ `manage`).
7. `test_ambiguous_verb_disambiguation`: Tests `found`, `train`, `design`, `document` in technical vs non-technical contexts.
8. `test_unknown_verb_triggers_human_review`: Unmapped verb triggers `UNKNOWN_VERB_TIER`. Can be sanctioned only via `001-background/custom_verbs.json`. Inline comment overrides in resumes are rejected.
9. `test_uncited_bullet_rejected`: Uncited bullet raises `UncitedBulletError`.
10. `test_strict_single_citation_enforcement`: Comma-separated citations or multiple IDs per bullet are rejected with `InvalidCitationGrammarError`.
11. `test_path_confinement_and_traversal_rejection`: `<!-- src: ../../secret.md -->` fails with `SecurityViolation`.
12. `test_exclude_templates_from_crawl`: Crawl on `tests/fixtures/template_vault/` ignores `templates/` and avoids collisions.
13. `test_duplicate_background_id_fails`: Crawl on `tests/fixtures/dup_vault/` raises `DuplicateBackgroundIdError`.
14. `test_unverified_provenance_fails`: Note with `human_verified: false` fails with `UnverifiedSourceViolation`.
15. `test_attestation_hash_mismatch_fails`: Note modified after attestation fails with `AttestationHashMismatchViolation`.
16. `test_demo_citation_rejected_in_production`: Citing `demo: true` note without `--allow-demo` fails with `DemoCitationInProductionError`.
17. `test_ungrounded_technology_fails_with_specific_code`: Technology "Kubernetes" in bullet but absent from cited note raises `UngroundedTechnologyViolation`.
18. `test_compile_cv_blocks_compilation_on_audit_failure`: `compile_cv.py` halts and returns exit code 1 if `verify_integrity.py` fails on the target `.tex` file.

- [ ] **Step 2: Implement `scripts/verify_integrity.py`**
1. **CLI sys.path Bootstrap**: Robust path bootstrap for standalone execution.
2. **Multi-line Parser for MD & LaTeX**: Aggregates continuation lines, parses balanced braces, strips formatting commands while preserving inner text, and unescapes LaTeX entities.
3. **Strict 1-to-1 Citation Binding**: Captures citation token, validates against `^[a-zA-Z0-9_\-]+$`. Rejects `..` traversal with `SecurityViolation`. Rejects missing citation with `UncitedBulletError`. Rejects multi-ID commas with `InvalidCitationGrammarError`.
4. **Path Confinement & Cryptographic Attestation**: Skips `templates/`, checks duplicate IDs (`DuplicateBackgroundIdError`), validates `human_verified: true`, verifies body SHA-256 equals `attestation_hash`.
5. **Google XYZ Verb Grounding Engine**:
   - Total ordering: Tier 1 (Leadership) > Tier 2 (Engineering) > Tier 3 (Support) > Tier 4 (Analysis).
   - Activity class enforcement: Analysis (Tier 4) cannot escalate to Implementation (Tier 1/2).
   - In XYZ bullets, extracts outcome verb ("Reduced") to bind metric, and extracts candidate action verb to verify against note's action clause.
   - Pure-Python lemmatizer covering irregulars without naive suffix truncation.
   - Ambiguous verb disambiguation (`found`, `train`, `design`, `document`).
   - Unknown verbs flag `UNKNOWN_VERB_TIER` (human sanction via `custom_verbs.json` only; surfaces count of overrides in CLI output).
6. **Token-Normalized & Context-Bound Metric Verifier**: Normalizes units, ignores calendar years and versions. Context-binds metrics using technical entity matching or canonical domain synonym maps (Latency, Throughput, Accuracy, Efficiency, Coverage).
7. **Technical Term Grounding & Fail-Open Flags**: Verifies technologies against taxonomy and cited note; flags unknown capitalized tokens.
8. **Gate Target & Compilation Enforcer**: Integrated into `compile_cv.py` to audit the exact target `.tex` before running `tectonic`/`pdflatex`.

- [ ] **Step 3: Run test to verify pass and commit**
```bash
git add scripts/verify_integrity.py 002-cv/scripts/compile_cv.py tests/test_verify_integrity.py
git commit -m "feat(integrity): implement deterministic ground-truth mechanical gate with cryptographic attestation"
```

---

### Task 6: MD->TeX Citation Propagation, Drift Check & validate_ats Integration
**Files:**
- Modify: `002-cv/scripts/generate_resume_tex.py`
- Modify: `002-cv/scripts/validate_ats.py`
- Test: `tests/test_generate_resume_tex.py`
- Test: `tests/test_validate_ats.py`

- [ ] **Step 1: Update `generate_resume_tex.py` with citation propagation & drift check**
In `render_markdown_to_tex`:
- Extracts `<!-- src: <id> -->` from Markdown bullet points.
- Propagates into `% src: <id>` comment on generated LaTeX `\item` lines.
- Adds `check_markdown_latex_drift(md_path, tex_path)` verifying identical bullet counts and citation IDs between Markdown drafts and LaTeX outputs.
- [ ] **Step 2: Update `validate_ats.py` consuming `taxonomy.py`**
Implement `compare_resume_to_jd` consuming `taxonomy.py`. Label CLI and docstrings truthfully ("ATS Format & Technical Overlap Scanner").

- [ ] **Step 3: Run tests and commit**
```bash
git add 002-cv/scripts/generate_resume_tex.py 002-cv/scripts/validate_ats.py tests/test_generate_resume_tex.py tests/test_validate_ats.py
git commit -m "feat(cv): implement MD-to-TeX citation propagation, drift checks, and ATS taxonomy scanner"
```

---

## Milestone 3: Candidate Profile, Eligibility Gates & Discovery

### Task 7: Candidate Profile Schema & Migration (`candidate_profile.py`)
**Files:**
- Modify: `001-background/candidate_profile.py`
- Create: `001-background/preferences.example.json`
- Test: `tests/test_candidate_profile.py`

- [ ] **Step 1: Update candidate profile schema**
Add explicit fields: `citizenship: list[str]`, `permanent_resident_countries: list[str]`, `requires_visa_sponsorship: bool | "unknown"`, `has_security_clearance: bool`, `home_country: str`.
- [ ] **Step 2: Provide `preferences.example.json` and migration fallbacks**
Handle missing fields safely: if fields are unconfigured, return `"unknown"` to route listings to review rather than hard-disqualifying. Domestic matching checks `home_country`.

- [ ] **Step 3: Commit changes**
```bash
git add 001-background/candidate_profile.py 001-background/preferences.example.json tests/test_candidate_profile.py
git commit -m "feat(profile): update candidate profile schema with granular authorization and unknown fallbacks"
```

---

### Task 8: Hard-Gated Opportunity Evaluation with Negation & Scoring
**Files:**
- Modify: `004-work-opportunities/scripts/scan_opportunities.py`
- Test: `tests/test_scan_opportunities.py`

- [ ] **Step 1: Write failing tests in `tests/test_scan_opportunities.py`**
Test requirements:
1. Sponsorship denial regex suite: matches "no visa sponsorship", "sponsorship is not available", "we do not sponsor", "cannot sponsor", "can't sponsor", "unable to sponsor" (with/without object), plural "visas", "not eligible for sponsorship", "authorized to work without sponsorship".
2. Sponsorship positive negation: "no sponsorship required" does NOT disqualify.
3. Citizenship & PR handling: "US Citizen or Permanent Resident" permits permanent residents (`"US" in permanent_resident_countries`).
4. Strict citizenship negation tests:
   - "US citizenship is not required" and "no US citizenship required" do NOT disqualify.
   - "must not only be authorized but US citizenship required" DOES disqualify non-citizens.
5. Clearance patterns: distinguishes "active clearance required" from "ability to obtain".
6. Unknown profile status: routes to `needs_review` rather than hard zero.
7. Confidence-aware gating: metadata-only matches route to `needs_review` soft flag; full JD matches trigger `non-eligible`.
8. Pinned SimplifyJobs feed flags:
   - `🛂` = No Visa Sponsorship (disqualifies only if candidate needs sponsorship; does NOT disqualify US citizens).
   - `🇺🇸` = US Citizenship Required (disqualifies non-citizens).
   - `🔒` = Closed application (marks status closed).
   - `🇨🇦` = Canada Opportunity.
9. Heuristic alignment scoring (0–100): Domain Match (0-40) + Location Fit (0-30) + Experience Fit (0-30). Mapped to Vault Tiers: Tier 1 (>=90), Tier 2 (75-89), Tier 3 (50-74), Tier 4 (<50).

- [ ] **Step 2: Implement candidate-conditioned evaluation in `scan_opportunities.py`**
Condition disqualification strictly on profile flags:
- Sponsorship denied disqualifies ONLY IF `profile.requires_visa_sponsorship is True`.
- US citizenship required disqualifies ONLY IF `"US" not in profile.citizenship` AND `"US" not in profile.permanent_resident_countries`.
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
2. `test_lock_scoped_to_merge_and_write_only`: Network fetch happens outside lock; lock held strictly during merge-and-write (< 1 second).
3. `test_atomic_stale_lock_takeover_with_uuid`: Safely breaks lock older than 60s using unique takeover token.
4. `test_optimistic_version_fencing`: If file version increments during operation, raises `OptimisticLockError`.
5. `test_windows_replace_retry_backoff`: Retries `os.replace` on temporary `PermissionError` with exponential backoff.
6. `test_standalone_path_bootstrap`: Can import `storage.py` from `.agents/skills/...` without `PYTHONPATH`.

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
1. `test_explicit_origin_field_and_separate_funnels`: Tracks `origin` (`direct_application` vs `recruiter_inbound` vs `scout_feed`). Inbound roles do NOT credit applied/screening; rates reported separately.
2. `test_right_censoring_exclusion_across_all_stages`: In-flight records in any active non-terminal stage (`applied`, `oa_received`, `screening`, `interview`) whose age in that stage is below the maturity threshold are excluded from the conversion denominator.
3. `test_direct_funnel_pairwise_observed_transitions`: Direct jumps (`applied -> interview`) are counted as observed pairwise transitions and do not fabricate intermediate stage completions.
4. `test_initial_history_recorded`: When a new opportunity is created, `history` list initializes with `{"status": status, "date": date}`.
5. `test_minimum_sample_size_caveat`: If cohort $N < 10$, conversion percentages are suppressed with statistical caveat.
6. `test_canonical_8_stage_schema`: Validates stages against canonical schema (`wishlist`, `applied`, `oa_received`, `screening`, `interview`, `offer`, `rejected`, `withdrawn`).
7. `test_stage_specific_stale_alerts`: Detects stale `applied` (>14d), `oa_received` (>7d), `interview` (>10d).
8. `test_legacy_record_handling`: History-less records are tagged `legacy_untracked: true` and excluded from cohort rates.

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
2. Candidate contact allowlist: Reads `preferences.json` (or `preferences.example.json` in CI) and allowlists candidate email/phone inside resume artifacts (`002-cv/Custom/*.tex`, `template.tex`).
3. Precedence: `.piiignore` exact literals > candidate profile allowlist > RFC 2606 reserved domains.
4. Pattern-scoped business email exemption: Emails matching recruiter/hiring patterns (`recruiting@`, `jobs@`, `careers@`, `@*.greenhouse.io`, `@*.lever.co`) in job postings are exempt from personal candidate email detection. Candidate personal emails are audited everywhere.
5. Phone regex: matches 10-digit formats and allows designated fictional test exchange (`+1 555 0100` / `555-0100`). Excludes 10-digit epoch timestamps.
6. Staged mode scans *added lines only* (`+` lines from `git diff --cached -U0`), ensuring deletions are never blocked.
7. Scoped `.piiignore` for path/literal baselines.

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

### Task 13: CI Quality Gates & Truthful Documentation Verification
**Files:**
- Create: `.github/workflows/ci.yml`
- Modify: `README.md`
- Modify: `AGENTS.md`
- Modify: `GEMINI.md`
- Modify: `CLAUDE.md`

- [ ] **Step 1: Create `.github/workflows/ci.yml` with pipefail and explicit return code assertions**
Run pytest, tracked PII scan, and ground-truth auditor across all fixtures:
```yaml
- name: Run Ground-Truth Auditor on Fixtures
  shell: bash
  run: |
    set -eo pipefail
    # Valid fixtures against clean demo_vault must pass (exit code 0)
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo
    python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_metric_paraphrase.md --background tests/fixtures/demo_vault/ --allow-demo

    # Negative fixtures: run helper asserting exit code 1 AND specific violation code
    assert_violation() {
      local file="$1"
      local bg="$2"
      local expected="$3"
      set +e
      out=$(python scripts/verify_integrity.py --resume "$file" --background "$bg" --allow-demo 2>&1)
      code=$?
      set -e
      if [ $code -ne 1 ]; then
        echo "FAILED: $file exited with code $code, expected 1"
        exit 1
      fi
      if ! echo "$out" | grep -q "$expected"; then
        echo "FAILED: $file output did not contain expected violation '$expected'. Output: $out"
        exit 1
      fi
      echo "PASSED: $file correctly failed with $expected"
    }

    assert_violation "tests/fixtures/demo_resume_unverified_metric.md" "tests/fixtures/demo_vault/" "MetricMismatchViolation"
    assert_violation "tests/fixtures/demo_resume_metric_unbound.md" "tests/fixtures/demo_vault/" "MetricContextMismatchViolation"
    assert_violation "tests/fixtures/demo_resume_verb_escalation.md" "tests/fixtures/demo_vault/" "VerbEscalationViolation"
    assert_violation "tests/fixtures/demo_resume_verb_escalation_tier1.md" "tests/fixtures/demo_vault/" "VerbEscalationViolation"
    assert_violation "tests/fixtures/demo_resume_uncited_bullet.md" "tests/fixtures/demo_vault/" "UncitedBulletError"
    assert_violation "tests/fixtures/demo_resume_unrelated_citation.md" "tests/fixtures/demo_vault/" "UngroundedTechnologyViolation"
    assert_violation "tests/fixtures/demo_resume_traversal_citation.md" "tests/fixtures/demo_vault/" "SecurityViolation"
    assert_violation "tests/fixtures/demo_resume_valid.md" "tests/fixtures/dup_vault/" "DuplicateBackgroundIdError"
```
- [ ] **Step 2: Update documentation and add automated CI claim guard**
Purge marketing exaggerations across all agent-facing docs. Add CI step asserting zero matches for forbidden marketing phrases across all docs, skills, and prompts:
```yaml
- name: Verify Truth in Advertising Claims
  run: |
    ! grep -rEi "zero[\s-]hallucination|100% factual integrity|grounded 100%|hallucination[\s-]free|100% accurate" \
      README.md AGENTS.md CLAUDE.md GEMINI.md .agents/skills/ 003-extra/prompts/
```

- [ ] **Step 3: Commit changes**
```bash
git add .github/workflows/ci.yml README.md AGENTS.md GEMINI.md CLAUDE.md
git commit -m "ci: add GitHub Actions workflow asserting exact violation codes and verify truthful claims"
```

---

## Final Verification & Acceptance Gate

1. **Pytest Suite**: `pytest tests/ -v` (100% passing across baseline 79 tests and all new tests).
2. **PII Safety Audit**: `python scripts/check_pii.py --mode tracked` (Pass with 0 unallowlisted secrets).
3. **Deterministic Ground-Truth Audit**:
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.md --background tests/fixtures/demo_vault/ --allow-demo` (Passes).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_valid.tex --background tests/fixtures/demo_vault/ --allow-demo` (Passes).
   - `python scripts/verify_integrity.py --resume tests/fixtures/demo_resume_metric_paraphrase.md --background tests/fixtures/demo_vault/ --allow-demo` (Passes).
   - All 8 negative fixtures strictly fail with exit code 1 and their designated violation codes.
4. **Cryptographic Attestation Verification**: Verified notes pass body hash verification; modified notes fail with `AttestationHashMismatchViolation`.
5. **Offline Doctor Check**: `python setup_vault.py --doctor` (Passes).
6. **Truth in Advertising**: `! grep -rEi "zero[\s-]hallucination|100% factual integrity|grounded 100%|hallucination[\s-]free|100% accurate" README.md AGENTS.md CLAUDE.md GEMINI.md .agents/skills/ 003-extra/prompts/` (Passes).
7. **Git Cleanliness**: On `feat/ecosystem-integrations-roadmap`, clean working tree.
