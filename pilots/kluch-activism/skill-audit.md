# Pilot Audit: `explain-research` Skill

**Skill audited:** [SKILL.md](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md) (36 lines; no sibling files in its directory)  
**Pilot paper:** Kluch et al. (2023), *"Once You See It, You Can't Unsee It?: Racial Justice Activism and Articulations of Whiteness Among White Collegiate Athlete Activists"* (`Sociology of Sport Journal`, 40(3), 247–258; Boise State ScholarWorks accepted manuscript, PDF pp. 1–45 / manuscript pp. 1–43)  
**Deliverable produced:** [whiteness_activism_mindmap.html](file:///C:/Users/Pratham/.gemini/antigravity/brain/daf9928c-3aa8-4872-a4b2-ad208fa60a9d/whiteness_activism_mindmap.html)  
**Date:** December 3, 2026

> [!NOTE]
> Per the final instruction in [SKILL.md](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L36) (*"Change the skill on a later pilot only when an observed failure or a reader's feedback warrants it"*), this audit documents what happened during the run without modifying the skill file itself.

---

## Executive Summary

Overall, `explain-research` is unusually strong on **epistemic rigor, qualitative-evidence discipline, and interaction justification**. Following it directly caught an arithmetic/reporting discrepancy in the source manuscript's participant breakdown, prevented misclassifying athletes into mutually exclusive categories, and caught a real keyboard-focus bug before delivery.

Where the skill felt thin or silent was **implementation mechanics**: it intentionally omits UI theming/design-system guidance (no mention of Material Design, CSS tokens, or visual templates), does not address repository PDF pagination offsets or anti-bot/paywall gating behavior, and leaves wide room for ambiguity when a user asks for a spatial diagram (like a mind map) that must still adapt cleanly to a 360px mobile viewport.

---

## What the Skill Got Right

### 1. Enforcing primary-source verification & arithmetic checks ([L12–L20](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L12-L20))
- **Why it mattered:** Reading the full 45-page manuscript (rather than relying on the landing-page abstract or web search) surfaced four critical details that completely changed how the findings had to be framed:
  1. **Footnote 1 (MS p. 12) & Footnote 4 (MS p. 20):** The authors explicitly warn that self-identifying as an activist and using *"articulations of…"* reflects white participants' perceptions and *intent*, not verified antiracist *impact*.
  2. **Peer-review recoding (MS pp. 14–16):** The four themes were not purely inductive; reviewers pushed the team to re-code inductively derived themes deductively through Critical Whiteness Studies (e.g., *"Developing Racial Consciousness"* $\rightarrow$ *"Articulations of Racial Consciousness"*).
  3. **Sample sport-tally discrepancy (MS p. 13 vs. pp. 20, 26):** Checking the arithmetic in the Methods section revealed that the printed sport list sums to **11** (`4 + 2 + 1 + 1 + 1 + 1 + 1`) and omits basketball, even though Brynlee is quoted as a Division I women's basketball player (`MS pp. 20, 26`) and `MS p. 20` refers to *"the seven competing in sports such as basketball, football, and track and field."*
  4. **One-sided sample boundary (MS pp. 31–32):** No Black teammates were interviewed, so participant claims of improved relationships remain uncorroborated.

### 2. Separating speaker accounts, author patterns, and caveats ([L16–L18](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L16-L18))
- **Why it mattered:** The rule *"Keep experiences attached to the right people and settings"* and *"Code counts, quote counts and the order of themes do not establish prevalence or rank"* steered the design away from misleading quote-count bar charts. Instead, keeping every quote tied to its pseudonym showed that the *same* athletes (e.g., Olivia, Ava, Quinn, Finley, Summer) appeared across multiple themes—proving that the themes classify **frames of speech**, not fixed types of people.

### 3. The concrete interaction test ([L26](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L26))
- **Why it mattered:** Requiring the sentence *"The reader selects ___, which changes ___, so they can tell ___"* forced the UI to avoid a "click-through slideshow" where readers have to click just to read the basic takeaway. The initial load immediately displays the plain-language answer and an **Overview Synthesis**, while controls focus on comparing power effects (`Reinforces` vs. `Dual` vs. `Disruptive Potential`) and tracing cross-theme athletes.

### 4. Non-color coding, semantic tables, and pre-delivery testing ([L30–L36](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L30-L36))
- **Why it mattered:**
  - Combining text markers (`[!]`, `[~]`, `[+]`) with left-border accents ensured status never relied on color alone.
  - Including full semantic HTML reference tables below the mind map guaranteed equivalent lookup access without relying on SVG geometry.
  - Running automated state checks in [verify_states.mjs](file:///C:/Users/Pratham/.gemini/antigravity/brain/daf9928c-3aa8-4872-a4b2-ad208fa60a9d/scratch/verify_states.mjs) caught a real **keyboard-focus bug**: our initial `renderMindMapBranches()` wiped and rebuilt `#theme-branches` via `innerHTML = ''` on every click, which would have detached the active `<button>` and dropped keyboard focus on `Enter`/`Space`. Refactoring to in-place DOM updates resolved it before delivery.
  - The closing requirement (*"Report what ran and which user or assistive-technology checks remain untested"*) ensured complete honesty when headless Edge stalled in the sandbox.

---

## What Was Wrong, Ambiguous, or Missing

| Area | Observed Issue in This Pilot | Impact on Workflow |
| :--- | :--- | :--- |
| **1. Access blocks & fallback boundary ([L14](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L14))** | The landing page loaded cleanly (abstract + citation), while the PDF endpoint (`viewcontent.cgi`) was gated behind a Cloudflare anti-bot challenge. `L14` says *"If a source is inaccessible… narrow or qualify the claim"*, which conflicts in practice with `L16–L20` requiring methods, participant identifiers, and exact locators. | Had to stop and ask the user to open the PDF in their browser rather than producing an abstract-only explainer or attempting alternate URLs. The skill should clarify when to **stop for full text** vs. **deliver a narrowed abstract-only sketch**. |
| **2. Dual pagination in repository PDFs ([L16](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L16))** | Accepted author manuscripts (e.g., ScholarWorks) prepend cover pages, creating two page numbers (`PDF pp. 1–45` vs. `MS pp. 1–43`), line numbers (`1–935`), and missing journal page numbers (`247–258`). | Had to invent a dual notation (`MS p. X (PDF p. Y), lines A–B`) so readers viewing the PDF in a browser tab wouldn't get lost by a 2-page offset. |
| **3. No visual system, theme, or template guidance ([L28–L32](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L28-L32))** | The skill covers typography hierarchy, contrast, zoom, and reduced motion, but gives **zero guidance** on design systems (e.g., Material Design vs. Tailwind vs. host CSS variables), color tokens, or page layout structure. | All concrete styling, theming, inline-vs-standalone sizing, and CSP constraints had to come from [generative_ui](file:///C:/Users/Pratham/.gemini/antigravity/builtin/skills/generative_ui/SKILL.md) instead. Also explains why a user expecting themes/templates wouldn't find them here. |
| **4. Spatial diagram / mind-map mobile strategy ([L24, L32](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L24-L32))** | The skill discusses paragraphs, tables, and common-scale charts, but doesn't address **node-link / mind-map diagrams**—specifically how to prevent SVG labels from shrinking below readable size (`<12px`) on 360px screens. | Required engineering a hybrid DOM-button grid + desktop-only SVG Bezier overlay (`<768px` switches to a vertical indented branch tree) rather than a pure SVG canvas. |
| **5. Inferring unstated participant attributes ([L18](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L18))** | Aggregate demographics listed `N = 12` (5 men, 7 women; 2 first-years, 4 juniors, 5 seniors, 1 grad), while two individual pseudonyms omitted attributes in prose (`Ava` lacked class year; `Hudson` lacked sport/division/region/year). | Careful discipline was needed not to deduce missing individual attributes by subtracting aggregate counts. The skill mentions avoiding unwarranted timelines/ranks, but not avoiding deduction of missing individual traits. |
| **6. Verification fallback when live browsers fail ([L36](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L36))** | `L36` asks to test at a narrow/zoomed viewport and inspect accessible names/reading order, but headless Edge stalled inside the sandbox and offline environments block external Tailwind CDNs. | Had to build a custom Node DOM simulation ([verify_states.mjs](file:///C:/Users/Pratham/.gemini/antigravity/brain/daf9928c-3aa8-4872-a4b2-ad208fa60a9d/scratch/verify_states.mjs)) to test state logic and focus retention, while leaving visual pixel/zoom layout and screen-reader output explicitly flagged as untested. |
| **7. Single-paper scope vs. multi-paper requests ([L3, L12](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md#L3-L12))** | The skill assumes one primary paper per run (`"Turn an academic paper into…"`), without mentioning how to handle requests to map a cluster of papers (e.g., *"visualizing research papers, specifically sports ones"*). | Worked seamlessly once anchored to Kluch et al. (2023), but would need extension if applied to cross-paper literature mind mapping. |

---

## Candidate Refinements for a Future Revision (Not Applied Yet)

If a second pilot confirms these patterns, four small additions would tighten `explain-research` without bloating its 36-line simplicity:

1. **Clarify the PDF gate rule (`L14`):** Note explicitly that when full text is gated (paywall/anti-bot) and only an abstract is visible, pause and ask the user for the full text before making method/participant/locator claims (rather than summarizing from the abstract alone).
2. **Add repository pagination & unstated-attribute notes (`L16, L18`):** Recommend dual page locators (`MS p. / PDF p.`) for manuscripts with cover pages, and add *"do not infer unstated individual participant attributes from aggregate sample totals."*
3. **Add one line on node-link/diagram responsiveness (`L24, L32`):** State that spatial diagrams (mind maps, flowcharts) must keep text `>=12px` and collapse cleanly to a structured tree or semantic table on narrow viewports rather than scaling down a wide SVG.
4. **Clarify design-system neutrality (`L28–L32`):** Explicitly state whether visual styling should inherit the host/caller's UI framework (such as `generative_ui` tokens or a user-specified design system) so users know why templates/themes aren't bundled inside `explain-research`.
