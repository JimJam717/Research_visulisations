# ICM Architectural Audit: `Research_Visualization_Project`

**Audited against:** [`RinDig/icm-architect`](https://github.com/RinDig/icm-architect) (`SKILL.md`, `references/core.md`, `references/forms.md`, `references/bundle-from-sources.md`, `assets/templates/`, and `scripts/`)  
**Target audience:** Managing agent and repository owner  
**Date:** December 6, 2026  

---

## 1. Executive Summary

This repository already implements several core ideas of **Interpretable Context Methodology (ICM)** intuitively: it has a 14-line root routing file (`AGENTS.md`), a compact method skill (`skill/SKILL.md`) with lazy-loaded references (`skill/references/*.md`), per-paper working folders (`work/<paper-id>/`) holding scoped `README.md` and `evidence.md` files, and plain static deliverables (`outputs/`, `outputs_allesio/`, `index.html`, `yannick.html`, `alessio.html`).

Where the repo breaks down as a **repeatable multi-paper pipeline** is not the core idea—it is missing **ICM's operational skeleton**:

1. **No `CONTEXT.md` stage contracts or `check.md` gates:** Work flows through prose instructions in `skill/SKILL.md` and free-text `Stage` notes inside `work/*/README.md` instead of explicit contracts (`Inputs` / `Process` / `Outputs` / `Check`) with machine-readable `pass`/`fail` verdicts.
2. **No committed `_tools/` or `_templates/`:** Paper handoffs reference `verify_explainer.mjs`, `verify_states.mjs`, and PDF page extraction, yet zero scripts or copyable blank templates exist in the repository.
3. **Asymmetric structure across researcher collections:** Yannick Kluch's 6 papers follow `work/<slug>/` + `outputs/<slug>/index.html`, whereas Alessio Norrito's 5 papers sit flat in `outputs_allesio/<Full Title>.html` with 4 of 5 missing `work/` records entirely.
4. **No YAML frontmatter or generated indexes:** Status lives inside unstructured markdown prose, and `index.html`, `yannick.html`, and `alessio.html` are hand-edited rather than generated from record metadata.
5. **Broken/stale references in pilot archives & duplicated design notes:** `pilots/kluch-activism/*.md` contain external machine-specific `file:///c:/Users/...` paths, `pilots/empty-stands/` is an empty directory, and `design-resources/bookmarks.md` partially duplicates `skill/references/design-resources.md`.

**Bottom line:** Keep your current `work/<paper-id>/` per-paper resumability, and apply a **staged, referrer-safe ICM upgrade** that adds `_shared/`, `_templates/`, `_tools/`, `stages/*/CONTEXT.md`, YAML frontmatter on records, and `work/` parity for all 11 papers.

---

## 2. Current Inventory, Hidden Form, and File Classification

### 2.1 The Hidden Form in This Repo

Per `icm-architect/references/forms.md`, this workspace is naturally a **hybrid of three ICM forms**:

1. **Record Library (`work/<paper-id>/`):** Each paper is a repeating record that accumulates source verification, reader task decisions, handoff state, and QA checks.
2. **Pipeline (`01_intake` → `02_extract-verify` → `03_build` → `04_qa-publish`):** Every paper passes through the same four checked stages to emit an accessible Read + Explore HTML deliverable.
3. **Knowledge Bundle from Sources (`evidence.md` + `papers/inbox/`):** Every claim, quote, and statistic must stay traceable to verbatim source passages with exact page locators and stated caveats/limits.

In addition, the root site (`index.html`, `yannick.html`, `alessio.html`) acts as an **Umbrella catalog** over two author collections (`outputs/` for Yannick Kluch, `outputs_allesio/` for Alessio Norrito).

### 2.2 Measured File Sizes & Context Footprint

| File / Area | Observed Size | ICM Layer | Notes |
| --- | --- | --- | --- |
| `AGENTS.md` | 14 lines (~1.9 KB) | **L0** (Entry router) | Clean and concise; well under 60-line / 300–800 token budget. |
| `CLAUDE.md` / `GEMINI.md` | *Missing* | **L0** (Tool pointers) | Needed as 1-line pointers (`@AGENTS.md` / `@./AGENTS.md`) for multi-tool compatibility. |
| Root `CONTEXT.md` | *Missing* | **L1** (Pipeline/schema map) | Currently folded partly into `AGENTS.md` and `skill/SKILL.md`. |
| Stage `CONTEXT.md` files | *Missing* | **L2** (Stage control) | Currently implied inside `skill/SKILL.md` sections. |
| `skill/SKILL.md` | 48 lines (6.7 KB) | **L3** (Factory method) | Combines 4 stages in one file (~1,700 tokens); compact, but mixes stages. |
| `skill/references/*.md` (3 files) | 13–30 lines (2.3–7.5 KB) | **L3** (Factory rules) | Well-scoped (`accessibility.md`, `interactive-design.md`, `design-resources.md`). |
| `design-resources/bookmarks.md` | 11 lines | **L3** (Duplicate) | Overlaps with `skill/references/design-resources.md`. |
| `work/*/README.md` (7 folders) | 24–31 lines (3.3–4.4 KB) | **L4** (Record state) | No YAML frontmatter; `niamey-sport` exists, other 4 `outputs_allesio/` papers lack `work/`. |
| `work/*/evidence.md` (7 folders) | 35–67 lines (4.1–9.5 KB) | **L4** (Claim shelf) | Strong structure (ID, scope, support/locator, caveat, state), but no automated quote/link check. |
| `outputs/*/index.html` (6 files) | ~650–850 lines each | **L4** (Product) | Standalone Read + Explore HTML; zero external JS/CSS dependencies. |
| `outputs_allesio/*.html` (5 files) | ~850–900 lines each | **L4** (Product) | Flat files with spaces and `’` in filenames; 4 lack `work/` records. |
| `papers/inbox/` (11 PDFs) | 14.92 MB total | **L4** (Raw sources) | `Yannick/` (6 PDFs) and `Alessio/` (5 PDFs). `_Your voice...pdf` has leading `_`. |
| `pilots/` | 3 folders (`kluch-activism`, `niamey-sport`, `empty-stands`) | **Archive / Notes** | `empty-stands/` is empty; `kluch-activism/*.md` has broken local `C:\Users\...` links. |
| `.explainer-work/` | `niamey-qa/*.png`, `niamey.json` | **Scratch / Untracked** | Ignored in `.gitignore`; working PNG page renders and intermediate JSON. |
| `index.html`, `yannick.html`, `alessio.html` | 46–70 lines each | **Product Catalog** | Hand-maintained GitHub Pages entry hubs. |

### 2.3 File Role Classification (ICM Restructure Step 3)

- **Catalog:** `AGENTS.md`, `README.md`, `index.html`, `yannick.html`, `alessio.html`
- **Contract:** *(Missing)* — currently split informally across `AGENTS.md` (lines 9–12), `skill/SKILL.md`, and `work/*/README.md` (`Handoff` section)
- **Factory:** `skill/SKILL.md`, `skill/references/*`, `design-resources/bookmarks.md`
- **Product:** `papers/inbox/*` (raw sources), `work/*` (intermediate evidence records), `outputs/*`, `outputs_allesio/*`
- **Dead / Archive candidates:** `pilots/empty-stands/` (empty directory), `pilots/kluch-activism/*` and `pilots/niamey-sport/*` (completed historical pilots → move to `_archive/pilots/` only after fixing/preserving referrers, or mark explicitly as archive in `AGENTS.md`)

---

## 3. Evaluation Against the 10 ICM Invariants & the Walk Test

### 3.1 The 10 Invariants Scorecard

| # | ICM Invariant (`icm-architect/SKILL.md`) | Status | Observed Evidence & Specific Gap |
| --- | --- | --- | --- |
| **1** | **One folder, one job** | **Partial** | `work/<id>/` mixes intake metadata, design decisions, and QA logs inside `README.md`; `outputs_allesio/` dumps 5 HTML files flat without per-paper folders; `pilots/empty-stands/` has no purpose or files. |
| **2** | **A small, stable entry file (`AGENTS.md`)** | **Pass (needs minor sync)** | `AGENTS.md` is 14 lines and routes cleanly without payload. Gaps: missing `CLAUDE.md`/`GEMINI.md` 1-line pointers, and does not yet mention `yannick.html`, `alessio.html`, `.nojekyll`, or `ICM-AUDIT.md`. |
| **3** | **Numbering encodes order** | **Fail** | No `01_`, `02_`, ... stage sequence folders exist anywhere in the repo. Execution order lives only as prose headings inside `skill/SKILL.md`. |
| **4** | **Every working folder has a `CONTEXT.md` contract** | **Fail** | Zero `CONTEXT.md` files exist. Neither `work/` nor `skill/` declares explicit `## Inputs` (`Working` vs `Reference` + `Do NOT load`), `## Outputs`, or `## Check`. |
| **5** | **Factory vs. product separation** | **Partial** | `skill/` (factory) is cleanly separated from `work/` and `outputs/` (product). However, HTML shell CSS/JS and `verify_explainer.mjs` are duplicated/ephemeral instead of living as reusable factory assets in `_shared/`, `_templates/`, and `_tools/`. |
| **6** | **Every step ends at a check (`check.md`)** | **Partial** | `work/*/README.md` records `Passed` / `Untested` prose notes, and `pilots/niamey-sport/audit.md` has an acceptance grid, **but there are no `check.md` gate files** (`pass` / `fail: <why>`) blocking promotion from draft to published hub. |
| **7** | **Load only what the step needs (<8,000 tokens)** | **Pass** | Individual `work/*/README.md` (3–4 KB), `evidence.md` (4–9.5 KB), and `skill/references/*.md` (2–7.5 KB) stay well under 8k tokens. Risk: without `Do NOT load` lists in `CONTEXT.md`, an agent may read an entire 830-line HTML output or all 7 `work/` folders unnecessarily. |
| **8** | **Plain text, linkable, queryable** | **Partial** | Markdown files use `# ` first headings and relative links. Gaps: **zero YAML frontmatter** on `work/*` notes; `pilots/kluch-activism/*.md` contain external machine-specific `file:///c:/Users/...` links; no `_tools/links.py` script in repo. |
| **9** | **Status lives on disk; generated indexes** | **Fail** | Status is buried in prose (`Stage · Draft built...`), not in a queryable frontmatter `status:` field. `index.html`, `yannick.html`, and `alessio.html` are hand-edited, and no `_index.md` exists for `work/`. |
| **10** | **Instantiate by copying (`_templates/`, `_tools/`)** | **Partial** | `AGENTS.md` says *"use the Niamey files as the pattern"* (copying a live filled instance rather than a blank template). Per `icm-architect`, **method and instance must live apart** in `_templates/`. Zero `_tools/` scripts are committed. |

### 3.2 Cold "Walk Test" Results (Simulated Memoryless Agent)

1. **Root orientation (`AGENTS.md` + ≤2 reads):** **Pass with caveat.** Reading `AGENTS.md` → `skill/SKILL.md` → `work/niamey-sport/README.md` orients the agent on *existing* Yannick papers and Niamey. **Fails** for the other 4 Alessio papers (`outputs_allesio/`), which have no `work/` entry at all.
2. **Working folder contracts (`CONTEXT.md`):** **Fail.** Opening `work/high-school-activism/` reveals `README.md` and `evidence.md`, neither of which specifies exact command steps, `Do NOT load` exclusions, or the concrete pass/fail check script.
3. **Status purely from disk:** **Partial.** Human-readable prose describes status, but no script can query `status:` across all 11 papers or check `check.md` gates.
4. **No payload in routing files:** **Pass.** `AGENTS.md` contains only routing and brief policy.
5. **One home per fact:** **Partial fail.**
   - Design references live in both `design-resources/bookmarks.md` and `skill/references/design-resources.md`.
   - Paper titles/descriptions/URLs are duplicated across `work/*/README.md`, each `index.html` `<meta>`/`<header>`, root `index.html`, `yannick.html`, and `alessio.html`.
   - Niamey has two competing documentation homes (`pilots/niamey-sport/audit.md` against the MMU repository PDF vs. `work/niamey-sport/README.md` against the supplied issue PDF).
6. **Link resolution (`links.py`):** **Partial.** HTML relative links and PDF paths in `outputs/` and `outputs_allesio/` were verified clean (256 links, 0 failures), **but** markdown links in `pilots/kluch-activism/*.md` point to broken external paths (`C:\Users\Pratham\Documents\Codex\...` and `C:\Users\Pratham\.gemini\antigravity\brain\daf9928c-...`), and no `_tools/links.py` runs on `.md` files.
7. **Token budget (<8k tokens per step):** **Pass** for markdown files; **at risk** during HTML editing unless HTML builds are templated or sectioned cleanly.
8. **Broken invariants explained in place:** **Fail.** Deviations (like `outputs_allesio/` lacking `work/` folders or flat naming) are unexplained.

---

## 4. Detailed Findings & Specific Improvements for This Pipeline

### Finding 1 — Missing Pipeline Sequence & Stage Contracts (`L1` + `L2`)

Right now, `skill/SKILL.md` mixes four distinct jobs in one 48-line file:
1. Framing the audience/question and checking source access
2. Reading the PDF, checking arithmetic/pagination, and recording `evidence.md`
3. Designing & building the Read + Explore HTML explainer
4. Running automated DOM/a11y/link checks and recording the acceptance grid

**What to change:**
- Add a root **`CONTEXT.md`** (`L1`) defining the 4-stage pipeline, record lifecycle (`intake → evidence-checked → built → qa-passed → published`), and shared rules.
- Add **`stages/`** with numbered `CONTEXT.md` stage contracts (`L2`) modeled on `icm-architect/assets/templates/stage-CONTEXT.md`:
  - `stages/01_intake/CONTEXT.md` — Register PDF in `papers/inbox/<collection>/`, compute SHA-256 + page count, instantiate `work/<paper-id>/` from `_templates/`, and check redistribution status for GitHub Pages.
  - `stages/02_evidence/CONTEXT.md` — Read full primary text (or render pages to `.explainer-work/<paper-id>/` via script if scanned/tabular), verify pagination offset, write `work/<paper-id>/evidence.md`, run quote/locator verification, stop for human/check gate (`check.md`) before building HTML.
  - `stages/03_build/CONTEXT.md` — Build `outputs/<paper-id>/index.html` from `work/<paper-id>/` using `_shared/` design/a11y rules and `_templates/explainer-shell.html`, keeping Read functional without JS.
  - `stages/04_qa-publish/CONTEXT.md` — Run `_tools/verify_explainer.py` (or `.mjs`), `_tools/links.py`, accessibility acceptance checks, rebuild `index.html` / `yannick.html` / `alessio.html` via `_tools/build_hubs.py`, and emit `check.md` (`pass` or `fail: <why>`).
- Each stage `CONTEXT.md` must include explicit **`Do NOT load:`** lines (e.g., Stage 2 must not load `outputs/` HTML or `design-resources.md`; Stage 3 must not re-read raw 60-page PDFs when `work/<paper-id>/evidence.md` is verified).

### Finding 2 — Missing `_tools/` Scripts & `_templates/` Stamp (Invariants 6, 8, 9, 10)

`work/*/README.md` currently cites `verify_explainer.mjs` as having passed, yet that script is not in the repository. Meanwhile, `icm-architect/scripts/` provides tested standard-library Python tools that directly solve your exact pain points.

**What to create in `_tools/`:**
1. **`_tools/links.py`** (adapted from `icm-architect/scripts/links.py`): Verify every markdown link, `Inputs` path, and HTML `href`/`src` (plus exact segment case on Windows so Linux/GitHub Pages deploys never 404).
2. **`_tools/index.py`** (from `icm-architect/scripts/index.py`): Auto-generate `work/_index.md` from YAML frontmatter in `work/*/README.md` so pipeline status across all papers is always one read away.
3. **`_tools/quotes.py`** (adapted from `icm-architect/scripts/quotes.py` + PDF text extraction): Check verbatim quotes in `work/*/evidence.md` against extracted raw text in `.explainer-work/<paper-id>/raw.txt` so quotes never drift or drop negations.
4. **`_tools/verify_explainer.py` (or `.mjs`)**: Check every delivered HTML explainer for unique `id`s, valid `#fragment` targets, zero root-relative `/` links, exact-case `papers/inbox/` targets, required WCAG landmarks (`<html lang>`, skip link, `<main>`, `prefers-reduced-motion`, `forced-colors`), and Read-vs-Explore evidence ID parity—writing `work/<paper-id>/check.md` (`pass` / `fail: <why>`).
5. **`_tools/build_hubs.py`**: Read structured YAML frontmatter from `work/*/README.md` to generate `index.html`, `yannick.html`, and `alessio.html` automatically, eliminating manual duplication across three HTML hub files.

**What to create in `_templates/`:**
- `_templates/paper-record/README.md` (blank starter with YAML frontmatter, replacing "copy Niamey")
- `_templates/paper-record/evidence.md` (blank starter with claim block format)
- `_templates/stage-CONTEXT.md`
- `_templates/check.md`

### Finding 3 — `work/` & `outputs/` Asymmetry (`outputs_allesio/` vs `outputs/`)

Right now:
- `outputs/` uses `<paper-id>/index.html` and every paper has a matching `work/<paper-id>/` folder.
- `outputs_allesio/` uses flat filenames with spaces and curly apostrophes (`Organised sport in Niamey’s refugee sites - a multilevel analysis of changes between 2019 and 2022.html`), and **4 of the 5 papers have no `work/` folder**:
  - `Between hope and cruel optimism...` → no `work/` folder
  - `Deconstructing sport for development and peace in China...` → no `work/` folder
  - `The global life of the football shirt...` → no `work/` folder
  - `Understanding cross-cultural interactions...` → no `work/` folder

**Recommended policy (safe migration):**
- **Backfill `work/<paper-id>/` (`README.md` + `evidence.md`)** for those 4 Alessio papers so all 11 explainers have uniform, inspectable ICM state and can be indexed/built by `_tools/index.py` and `_tools/build_hubs.py`.
- **Decide on `outputs_allesio/` filenames carefully:**
  - *Conservative option (zero link breakage for any shared URLs):* Keep `outputs_allesio/*.html` in place and store `deliverable:` in each `work/<paper-id>/README.md` frontmatter pointing to `outputs_allesio/...`.
  - *Clean-URL option (recommended before sending links to Prof. Alessio Norrito):* Migrate those 5 files into `outputs/<paper-id>/index.html` (matching Yannick's clean slug URLs like `outputs/niamey-sport/`), **updating all referrers in the same commit**: `alessio.html`, `index.html`, `work/niamey-sport/README.md`, `AGENTS.md`, and the relative `../../papers/inbox/Alessio/...` and `../../alessio.html` links inside the 5 HTML files. (Follow `icm-architect` Restructure Step 6: copy → verify parity → update referrers → remove old files.)

### Finding 4 — Duplication, Stale Pilots, and Missing Tool Pointers

- **Consolidate `design-resources/`:** Merge any unique details from `design-resources/bookmarks.md` into `skill/references/design-resources.md` and archive/remove `design-resources/` so there is one home per fact.
- **Clean up `pilots/`:**
  - Remove empty `pilots/empty-stands/`.
  - Move `pilots/kluch-activism/` and `pilots/niamey-sport/` under `_archive/pilots/` (or add a `pilots/CONTEXT.md` marking them `status: archived, historical reference only`), and replace/annotate the broken external `C:\Users\Pratham\Documents\Codex\...` links in `pilots/kluch-activism/skill-audit.md` and `interactive-retrospective.md` so `_tools/links.py` passes cleanly.
- **Keep `AGENTS.md` + add tool pointers:**
  - Create `CLAUDE.md` containing `@AGENTS.md` and `GEMINI.md` containing `@./AGENTS.md` (single-line pointers per `icm-architect/references/core.md`).
  - Update `AGENTS.md` (keeping it under ~45 lines) to point to `CONTEXT.md`, `stages/`, `_templates/`, `_tools/`, `yannick.html`, and `alessio.html`.
- **Keep `.nojekyll` and `.gitignore` alignment:**
  - `.nojekyll` is already added at root (essential for `_Your voice is power!_...pdf` on GitHub Pages).
  - Keep `.explainer-work/` ignored in `.gitignore` as raw intermediate extraction/screenshot scratch space (`raw.txt` per paper can live here for `_tools/quotes.py` verification during builds without bloating Git).

---

## 5. Proposed Target ICM Tree

```text
Research_Visualization_Project/
├─ AGENTS.md                       # L0: <45-line identity + routing table (no payload)
├─ CLAUDE.md                       # L0: @AGENTS.md
├─ GEMINI.md                       # L0: @./AGENTS.md
├─ CONTEXT.md                      # L1: Pipeline overview, record lifecycle, walk test rules
├─ README.md                       # Human/GitHub README (publishing + usage)
├─ ICM-AUDIT.md                    # This audit (archive once migration completes)
├─ .nojekyll                       # Required for GitHub Pages (_-prefixed PDFs)
├─ index.html                      # Generated by _tools/build_hubs.py
├─ yannick.html                    # Generated by _tools/build_hubs.py
├─ alessio.html                    # Generated by _tools/build_hubs.py
├─ _shared/                        # L3 Factory (moved/consolidated from skill/)
│  ├─ method.md                    # Core explain-research rules (from skill/SKILL.md)
│  ├─ accessibility.md             # From skill/references/accessibility.md
│  ├─ interactive-design.md        # From skill/references/interactive-design.md
│  └─ design-resources.md          # Merged with design-resources/bookmarks.md
├─ _templates/                     # L3 Blank stamps (never edited per run)
│  ├─ paper-record/
│  │  ├─ README.md
│  │  └─ evidence.md
│  ├─ stage-CONTEXT.md
│  └─ check.md
├─ _tools/                         # L3 Deterministic stdlib Python / Node scripts
│  ├─ links.py                     # Markdown + HTML + case-exact path verifier
│  ├─ index.py                     # Generates work/_index.md from frontmatter
│  ├─ quotes.py                    # Verifies verbatim quotes in evidence.md vs extracted text
│  ├─ verify_explainer.py          # Checks HTML accessibility hooks, IDs, Read/Explore parity
│  └─ build_hubs.py                # Generates index.html, yannick.html, alessio.html
├─ stages/                         # L2 Stage contracts (numbered sequence)
│  ├─ 01_intake/CONTEXT.md
│  ├─ 02_evidence/CONTEXT.md
│  ├─ 03_build/CONTEXT.md
│  └─ 04_qa-publish/CONTEXT.md
├─ papers/
│  └─ inbox/                       # Raw source PDFs (keep paths stable or update all referrers)
│     ├─ Yannick/
│     └─ Alessio/
├─ work/                           # L4 Record library (one folder per paper, uniform shape)
│  ├─ _index.md                    # Generated by _tools/index.py (never hand-edited)
│  ├─ arts-based-reflexivity/      {README.md (with YAML frontmatter), evidence.md, check.md}
│  ├─ collegiate-activism-support/ {README.md, evidence.md, check.md}
│  ├─ high-school-activism/        {README.md, evidence.md, check.md}
│  ├─ old-spice-masculinity/       {README.md, evidence.md, check.md}
│  ├─ social-justice-tpb/          {README.md, evidence.md, check.md}
│  ├─ white-athlete-whiteness/     {README.md, evidence.md, check.md}
│  ├─ niamey-sport/                {README.md, evidence.md, check.md}
│  ├─ refugee-hope-football/       {README.md, evidence.md, check.md}  # backfill
│  ├─ china-sdp-assemblage/        {README.md, evidence.md, check.md}  # backfill
│  ├─ football-shirt-life/         {README.md, evidence.md, check.md}  # backfill
│  └─ football-forced-migration/   {README.md, evidence.md, check.md}  # backfill
├─ outputs/                        # L4 Published deliverables (Yannick; optionally Alessio too)
├─ outputs_allesio/                # L4 Existing Alessio HTMLs (keep or migrate to outputs/)
└─ _archive/                       # Historical pilots (moved from pilots/)
```

*(Note: If Antigravity or another tool expects the skill directory at `skill/SKILL.md`, keep `skill/SKILL.md` as a thin pointer/wrapper to `AGENTS.md` + `stages/` + `_shared/`, or keep `skill/references/` in place and point `stages/*/CONTEXT.md` there so no external skill loader breaks.)*

---

## 6. Recommended Record Frontmatter Schema (`work/<paper-id>/README.md`)

Adding 8 lines of YAML frontmatter to every `work/<paper-id>/README.md` unlocks automated indexing (`_tools/index.py`) and automated hub generation (`_tools/build_hubs.py`) without altering the readable prose below it:

```yaml
---
type: paper-record
paper_id: high-school-activism
collection: yannick               # yannick | alessio
status: qa-passed                 # intake | evidence-checked | built | qa-passed | published
title: '"Your voice is power!" Examining Motivations and Opportunity Structures for High School Athlete Activism'
venue: Sport Management Review (2025)
mode: Read + Interactive Theme Map
summary: What motivates U.S. high school athletes to pursue activism and which school, sport, family, and community structures support them.
source_pdf: ../../papers/inbox/Yannick/_Your%20voice%20is%20power!_%20Examining%20Motivations%20and%20Opportunity%20Stru.pdf
source_sha256: CCF227CDBCC12819D7B402E2561469930304ADEA3B1D7C9FF4101F165BF91FC5
deliverable: outputs/high-school-activism/index.html
---
```

---

## 7. Phased Migration Plan for the Managing Agent

Follow `icm-architect` Restructure Rules (especially **Step 4: Find referrers before moving**, **Step 5: Approve migration map**, and **Step 6: Copy → verify parity → remove**, checking case-folding on Windows):

### Phase A — Non-breaking Skeleton (Zero path moves)
1. Create `CLAUDE.md`, `GEMINI.md`, and root `CONTEXT.md`.
2. Create `_templates/` (`paper-record/README.md`, `paper-record/evidence.md`, `stage-CONTEXT.md`, `check.md`).
3. Create `stages/01_intake/CONTEXT.md` through `stages/04_qa-publish/CONTEXT.md`.
4. Add `_tools/links.py`, `_tools/index.py`, and `_tools/verify_explainer.py`.
5. Run `python -I _tools/links.py` to establish a baseline report of broken/external links.

### Phase B — Record Standardization & Backfill
1. Add the YAML frontmatter block above to all 7 existing `work/*/README.md` files.
2. Backfill `work/<paper-id>/README.md` and `evidence.md` for the 4 Alessio papers currently missing `work/` records (`refugee-hope-football`, `china-sdp-assemblage`, `football-shirt-life`, `football-forced-migration`).
3. Generate `work/_index.md` via `python -I _tools/index.py work` and verify every record has a `check.md` (marking untested live screen-reader / 400%-zoom checks transparently as `fail` or `partial` until executed, or scoping the automated check verdict separately from manual AT sign-off).
4. Add `_tools/build_hubs.py` and verify its output matches `index.html`, `yannick.html`, and `alessio.html`.

### Phase C — Cleanup & Optional Path Normalization (Requires Owner Approval)
1. Merge `design-resources/bookmarks.md` into `skill/references/design-resources.md` and move `design-resources/` to `_archive/` (after updating any referrer in `AGENTS.md` or `skill/`).
2. Delete empty `pilots/empty-stands/` and move `pilots/kluch-activism/` + `pilots/niamey-sport/` to `_archive/pilots/` (cleaning up stale external `C:\Users\...` paths or excluding `_archive/` in `links.py`).
3. **Optional (ask owner before executing):** Normalize `outputs_allesio/*.html` into `outputs/<paper-id>/index.html` and update all relative PDF links (`../papers/` → `../../papers/`), hub links (`../alessio.html` → `../../alessio.html`), `alessio.html`, `index.html`, `work/*/README.md`, and `AGENTS.md` in one atomic commit.
4. Update `AGENTS.md` so every pointer reflects the new structure, keeping it under 50 lines.

---

## 8. Post-Migration Walk Test Checklist

The managing agent should declare the ICM migration complete only when a fresh, memoryless session passes all 8 checks:

- [ ] Reading `AGENTS.md` + `CONTEXT.md` + one `stages/*/CONTEXT.md` explains what to do next in **≤ 3 file reads**.
- [ ] Every working stage `CONTEXT.md` lists exact backticked `Working` and `Reference` inputs, a `Do NOT load` list, a numbered process, exact outputs, and a concrete `## Check`.
- [ ] Every one of the 11 papers has a uniform `work/<paper-id>/` record with YAML frontmatter and a `check.md` verdict.
- [ ] `work/_index.md`, `index.html`, `yannick.html`, and `alessio.html` are generated by `_tools/` scripts and never hand-edited.
- [ ] `python -I _tools/links.py` exits `0` across all `.md` and `.html` files (with exact case verification for Linux/GitHub Pages).
- [ ] `python -I _tools/verify_explainer.py` exits `0` across all 11 explainers.
- [ ] Any single stage read (`AGENTS.md` + `CONTEXT.md` + stage contract + stage references + single paper record) stays comfortably under **8,000 tokens**.
- [ ] `CLAUDE.md` and `GEMINI.md` are 1-line pointers to `AGENTS.md`, and `skill/SKILL.md` does not duplicate `CONTEXT.md` or `stages/`.

---

## 9. Mandatory Process Note: HTML-to-PDF Factual Accuracy Check

A **direct HTML-to-primary-PDF factual accuracy audit** (one independent check per paper) is **mandatory as part of the `04_qa-publish` pipeline stage** before any deliverable is marked `qa-passed` or `published`.

- **Do not rely solely on `evidence.md` or automated scripts:** Automated checks (`links.py`, `verify_explainer.py`, DOM/JS checks) confirm valid syntax and resolving `#page=N` links, but cannot catch substantive drift between the rendered HTML (Read prose, tables, and Explore JS data) and the source PDF.
- **Observed evidence (December 7, 2026 Yannick Kluch audit):** Running one dedicated auditor per paper directly against `papers/inbox/Yannick/*.pdf` caught issues that passed earlier checks—including 3 omitted predictors in an Explore regression model (`social-justice-tpb`), conflated commercial descriptions (`old-spice-masculinity`), misattributed actions/timings in Explore cards (`arts-based-reflexivity`), implied wrong sports/research gaps (`high-school-activism`), and subtle quote/sample overstatements (`white-athlete-whiteness`).
- **Required gate in `stages/04_qa-publish/CONTEXT.md` and `check.md`:** Every paper's QA gate must verify every statistic, model predictor, direct quote, participant/action attribution, study boundary, and `#page=N` anchor directly from the final HTML back to the primary PDF before publishing.
