# Skill Blueprint and Pilot Retrospective: Maximum Interactivity Research Explorer

**Authoring context:** Built and refined while adapting [SKILL.md](file:///c:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/.github/skills/explain-research/SKILL.md) onto Kluch et al. (2023), *"Once You See It, You Can't Unsee It?: Racial Justice Activism and Articulations of Whiteness Among White Collegiate Athlete Activists"* (`Sociology of Sport Journal`, 40(3), 247-258; Boise State ScholarWorks accepted manuscript, PDF pp. 1-45 / manuscript pp. 1-43).  
**Final deliverable:** [whiteness_activism_mindmap.html](file:///C:/Users/Pratham/.gemini/antigravity/brain/daf9928c-3aa8-4872-a4b2-ad208fa60a9d/whiteness_activism_mindmap.html)  
**Companion audit:** [explain_research_skill_audit.md](file:///C:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/explain_research_skill_audit.md)  
**Design references:** [design-resources.md](file:///C:/Users/Pratham/Documents/Codex/2026-12-03/scrollytelling-visualization/outputs/design-resources.md) (`heydamir/unslop`, `lucasmarkes/hairline`, `meta/astryx`, `21st-dev/magic-mcp`, `Nutlope/hallmark`)  
**Style rule:** **Do not use em-dashes at all** (`\u2014` or double-hyphen prose interruptions). Use commas, colons, parentheses, or semicolons instead.

---

## 1. Purpose and When to Use This Approach

This document records everything learned, built, broken, fixed, and reconsidered when pushing a research explainer from a structured, accessible reading page into a **maximum-interactivity spatial workbench**.

Use this approach when a user explicitly asks for:
- High-touch, exploratory spatial mind mapping over a linear narrative.
- Direct manipulation (node dragging, canvas panning, scroll-wheel zooming, morphing layouts, pointer-reactive vector curves, instant hover previews, and multi-node side-by-side comparison).
- Rich domain-network exploration across entities (for example: themes, individual participants, quotes, and theoretical literature).

Do **not** treat this as a silent replacement for an accessible reading explainer when accessibility, narrow mobile reading (`360px`), keyboard-only navigation, or screen-reader parity are required. Section 4 documents the exact tradeoffs.

---

## 2. Full Chronology: What We Did and Our Thought Process

### Phase 1: Paper Acquisition, Access Gate, and Primary Verification
1. **Challenge encountered:** Fetching the Boise State ScholarWorks landing page (`https://scholarworks.boisestate.edu/kinesiology_facpubs/226/`) succeeded and yielded the title, citation, abstract, and `bepress_citation_pdf_url` link (`viewcontent.cgi`). Attempting to download the PDF programmatically hit a Cloudflare managed JavaScript/cookie anti-bot challenge (`window._cf_chl_opt`).
2. **Decision:** Stopped immediately rather than attempting to bypass Cloudflare or fabricating a visualization from the abstract alone, because `explain-research` requires verifying methods, participant attributes, exact locators, and caveats from the full text. Asked the user to open the PDF in a visible browser tab.
3. **What full-text reading revealed:**
   - **Dual pagination:** The repository PDF contained 45 pages (2 ScholarWorks cover pages plus 43 manuscript pages with line numbers `1-935`), creating a 2-page offset between PDF page numbers and manuscript page numbers. We standardized on dual locators (`MS p. X (PDF p. Y), lines A-B`) so readers viewing either numbering scheme stay oriented.
   - **Qualitative boundaries (Footnotes 1, 2, 4 and Conclusion):** Self-identifying as an activist and using *"articulations of..."* reflects white athletes' intent and self-perception, not verified real-world impact; Black teammates were not interviewed; and barriers/facilitators were split into a second manuscript.
   - **Two-round coding shift (MS pp. 14-16):** Peer reviewers pushed the authors to re-code initial inductive phenomenological themes deductively through Critical Whiteness Studies (`"Developing Racial Consciousness"` became `"Articulations of Racial Consciousness"`).
   - **Sample arithmetic discrepancy (MS p. 13 vs. pp. 20, 26):** Checking the demographic math confirmed `5 men + 7 women = 12` and `2 first-years + 4 juniors + 5 seniors + 1 graduate student = 12`, but revealed that the sport breakdown on `MS p. 13` (`4 + 2 + 1 + 1 + 1 + 1 + 1`) sums to **11** and omits basketball, even though Brynlee is quoted as a Division I women's basketball player (`MS pp. 20, 26`) and `MS p. 20` references *"the seven competing in sports such as basketball, football, and track and field."* We surfaced this discrepancy transparently and marked unstated individual traits (Ava's class year; Hudson's sport, division, region, and year) as `Not specified` rather than guessing by subtraction.

### Phase 2: First Build (Accessible Hybrid Tree Explainer)
- **Thought process:** Followed `explain-research` and `generative_ui` strictly: opened with a plain-language answer, built a DOM-button mind map with desktop-only SVG Bezier lines (`<768px` collapsed cleanly to a vertical tree), paired non-color symbols (`[!]`, `[~]`, `[+]`) with text labels, and placed full semantic reference tables below.
- **Bug caught by testing:** Running an automated Node DOM harness (`verify_states.mjs`) revealed that wiping `#theme-branches` via `innerHTML = ''` on every click detached the active `<button>` element, which would drop keyboard focus on `Enter`/`Space`. Refactoring `buildMindMapBranches()` to construct buttons once and update attributes in place fixed focus preservation.
- **Second fix caught by static linting:** Removed `height: 100%` from `.mindmap-svg` CSS (which risked collapsing or failing `generative_ui` viewport-relative height checks), replacing it with `inset: 0` plus explicit pixel `width`/`height` attributes computed from `getBoundingClientRect()`.

### Phase 3: Rework Using All Five Design Repositories
The user shared five design resources (`Unslop`, `Hairline`, `Astryx`, `21st Dev MCP`, `Hallmark`). Auditing our first build honestly against their rules revealed several concrete weaknesses:
1. **Hallmark (`Nutlope/hallmark` / `sloplint`) catches:** Our first version used tracked-uppercase eyebrows above headings, nested 3 levels of rounded bordered cards (card inside card inside card), and a generic 4-card glossary grid. We removed all uppercase eyebrows, eliminated `transition: all` in favor of explicit property transitions, and replaced nested cards with a single master-detail surface and ruled editorial dividers.
2. **Unslop (`heydamir/unslop`) catches:** Replaced ASCII bracket badges (`[!]`, `[~]`, `[+]`, `[?]`) with crisp `14px` SVG stroke icons and shortened node text to scannable single-line phrases.
3. **Hairline (`lucasmarkes/hairline`) additions:** Added a pure-geometry SVG structural motif with zero text inside the figure (Rule 10) and built a two-tier connector stroke hierarchy (`1.15px`/`1.25px` quiet edges vs. `2px`/`2.25px` active edges) with bounded pointer-reactive curve bending that resets cleanly to the rest pose.
4. **Astryx (`meta/astryx`) & 21st Dev (`21st-dev/magic-mcp`) additions:** Brought in semantic surface tokens, segmented mode tabs, and clean master-detail styling.

### Phase 4: Solving the Preview vs. Standalone Browser Color Bug
- **The bug the user observed:** Opening the HTML in Antigravity's preview pane showed full colors, while opening the same `.html` file in a regular browser showed unstyled black-and-white text.
- **Root cause:** Antigravity's `generative_ui` preview iframe injects semantic CSS custom properties (`--background`, `--card`, `--foreground`, `--primary`, `--warning`, `--error`, `--success`, `--chart-3`, etc.) onto `:root`, while its skill instructions forbid declaring static fallback colors on `:root` in CSS. Outside Antigravity, those `:root` variables did not exist, so `var(--...)` declarations failed.
- **Solution:** Do not touch `:root` in CSS. Instead, apply the palette dynamically onto `document.body.style` in JavaScript (`applyMatchaPalette()`). That gave identical colors inside both Antigravity's side-pane preview and standard desktop browsers (Chrome/Edge). After user testing across palettes, **Astryx Matcha** (`#f3f6f1` background, `#e7ede3` secondary surface, `#fbfdfb` card, `#2d6a4f` primary accent, `#182419` ink) proved cleanest and most legible, so we locked Astryx Matcha directly as the sole palette and removed the extra theme dropdown.

### Phase 5: Maximum Interactivity Workbench and Pruning Unneeded Features
When pivoting explicitly to **maximum interactivity** (temporarily setting aside accessibility constraints to explore the upper bound of interactive direct manipulation), we built:
- **23-node spatial canvas:** 1 central study node, 4 theme nodes, 12 athlete nodes, and 6 toggleable scholarly theory nodes (`Leonardo`, `Hextrum`, `Hughey / Chen & Mason`, `Foste & Irwin`, `Gorski / Harris & Patton`, `Eichstedt / DiAngelo`).
- **Direct manipulation:** Individual node dragging (pinning dragged nodes in place), background canvas panning, scroll-wheel zoom centered on cursor position plus `+`/`-`/`Fit`/`Reset` controls.
- **3 morphing spring-physics layouts:**
  1. `Constellation` (radial gravity clusters positioning cross-theme athletes between the themes they bridge).
  2. `Power Flow` (left-to-right analytical progression: Core -> Themes -> Athletes -> Theories).
  3. `Intent vs. Critique` (horizontal polarity spectrum from individual awareness on the left to structural accountability on the right).
- **Hairline pointer physics:** Live `#hairline-compass` rotation tracking cursor angle plus subtle quadratic curve flexing (`quad` Bezier control point offset) on pointer movement.
- **Hover ripple and floating inspect tooltip:** Hovering any node dims non-connected nodes, brightens connected edges, and displays a cursor-following summary card.
- **`Shift+Click` / Split Compare mode:** Lets the user pin any two nodes (for instance, `1. Racial Consciousness` beside `4. White Accountability`, or two athletes) inside the inspector simultaneously.
- **Multi-entity search and filters:** Real-time text matching across athlete names, sports, divisions, regions, notes, quotes, and scholar names, paired with `All NCAA` / `Div I` / `Div III` filters and `Theory Links (6)` toggle.
- **Cross-theme Co-Occurrence Matrix:** A 12 x 4 matrix highlighting which athletes bridge multiple themes, where clicking any `Quoted` cell previews that quote and clicking an athlete name jumps back into the Mind Map focused on them.

#### Pruning an Unnecessary Feature (Quote Sorting Quiz)
- We initially added a third tab (`Triage Challenge`, later clarified as `Quote Sorting Quiz`) to let readers guess whether 7 anonymized quotes reinforced, complicated, or disrupted racial power.
- **User feedback & takeaway:** Even though interactive quizzes are fun, it did not feel directly relevant to exploring this paper, and the label `"Triage"` created confusion. **Lesson:** Keep interactive quizzes strictly **opt-in** (build them only when requested or clearly relevant to the reader's goal), never bolt on extra tabs just because you can, and always name controls in plain everyday words.
- **Bug fixed during testing:** Replaced global `window.event?.shiftKey` inside `endDrag` with explicit `(e)` event parameters (`Boolean(e && e.shiftKey)`), hid `#hover-tooltip` on `pointerdown` so tooltips never block dragging, and gave `#edge-svg` explicit `absolute inset-0` positioning so edges stay 1:1 aligned with `#nodes-layer`.

---

## 3. Technical Checklist for Future Builds

Use this checklist when building a maximum-interactivity single-file HTML research explorer:

### A. Visual System and Browser Compatibility
1. **Default palette (`Astryx Matcha`):** Apply tokens onto `document.body` via JavaScript (never onto `:root` in CSS if embedding in Antigravity `generative_ui` frames):
   - `--background: #f3f6f1`
   - `--content: #e7ede3`
   - `--card: #fbfdfb`
   - `--border: #c7d3c0`
   - `--card-border: #dce5d7`
   - `--foreground: #182419`
   - `--muted-foreground: #516353`
   - `--primary: #2d6a4f`
   - `--primary-foreground: #ffffff`
   - `--link: #1d5b79`
   - `--warning: #c26a0a`
   - `--error: #be2c2c`
   - `--success: #16794c`
   - `--chart-3: #6b46c1`
2. **Unslop and Hallmark `sloplint` rules:**
   - Never use `transition: all`; specify explicit CSS properties (`border-color`, `background-color`, `opacity`, `color`).
   - Never place tracked-uppercase eyebrows above headings.
   - Never nest cards inside cards inside cards; use one workspace surface plus hairline dividers or left-ruled blockquotes.
   - Replace bracket tags (`[!]`, `[+]`) and decorative emojis with clean stroke icons or color dots paired with plain text.
   - Keep prose clean and **never use em-dashes**.
3. **Hairline vector craft:**
   - Separate quiet structural lines (`1.15px` `var(--border)`) from highlighted active pathways (`2.25px` semantic stroke).
   - Keep pure-geometry SVG diagrams free of text labels inside the figure geometry (Rule 10).
   - Use smooth spring or lerped interpolation for layout transitions and subtle curve responsiveness.

### B. Interactive Canvas Engineering
1. **Logical world coordinate space:** Keep nodes in fixed logical coordinates (e.g., `1200 x 820`) inside a single transformed `#canvas-world` (`transform-origin: 0 0; transform: translate(px, py) scale(zoom)`), and position both `#edge-svg` and `#nodes-layer` with `absolute inset-0` inside `#canvas-world`.
2. **Cursor-centered wheel zoom:** Compute zoom around `(cx, cy)` relative to `#canvas-shell` (`pan.x = cx - ((cx - pan.x) / oldZoom) * newZoom`) so zooming feels natural instead of drifting off-screen.
3. **Node drag vs. click disambiguation:** Record pointer start coordinates on `pointerdown`, flag `moved = true` only past a threshold (`> 4px`), use `setPointerCapture` so fast drags stay attached, hide hover tooltips on `pointerdown`, and pass `(e)` directly to `pointerup` so modifier clicks (`e.shiftKey`) work cross-browser.
4. **Auto-fit on load and resize:** Compute `fitCanvas()` dynamically from container width/height so the entire constellation fits on first paint without manual panning.
5. **Opt-in modules only:** Start with core spatial exploration (`Interactive Mind Map` plus an exact-lookup `Co-Occurrence Matrix` when entities span multiple themes). Add secondary interactive modes (such as quizzes or simulations) only when explicitly needed.

### C. Verification Standard
1. **Node DOM simulation (`verify_states.mjs`):** Even when headless Chromium hangs inside a sandbox, execute the script in a VM DOM harness to assert:
   - Palette tokens apply cleanly onto `document.body`.
   - Every node, layout morph, drag delta, zoom/pan/fit/reset step, pointer compass/curve update, `Shift+Click` Split Compare view, search/filter rule, and matrix cross-jump executes without throwing.
   - Zero `transition: all`, zero `:root` CSS overrides, zero `100vh`/`h-screen` layout traps, and **zero em-dashes** in copy.
2. **Evidence reconciliation:** Cross-check every quote, speaker pseudonym, demographic, and page/line locator directly against the primary PDF, and surface any source arithmetic discrepancies openly.
3. **Honest reporting:** Distinguish automated script checks from live visual/mouse testing in a physical browser.

---

## 4. Accessible Explainer vs. Maximum Interactivity Tradeoffs

| Dimension | Accessible Baseline (`explain-research`) | Maximum Interactivity Mode |
| :--- | :--- | :--- |
| **Primary interaction** | Stationary click/Enter/Space DOM buttons with persistent focus | Drag nodes, pan canvas, wheel zoom, pointer-reactive curves, hover tooltips |
| **Spatial layout** | Responsive grid collapsing to a vertical tree below `768px` | Scaled `1200 x 820` 2D world (`touch-action: none`) with morphing spring coordinates |
| **Lookup equivalent** | Full static HTML reference tables always visible below | Interactive `Co-Occurrence Matrix` tab jumping straight onto graph nodes |
| **Keyboard & screen reader** | Full Tab order, `aria-pressed`, `aria-live`, zero hover/drag dependencies | Optimized for mouse/trackpad exploration; hover previews, dragging, and canvas zoom sacrifice screen-reader and keyboard parity |
| **Motion** | Static or reduced under `prefers-reduced-motion` | Continuous spring layout transitions and live pointer tracking |

**Guideline for future builds:** Choose the accessible baseline by default whenever an explainer targets broad public readership, mobile phones, or assistive technology; switch to maximum interactivity when the user explicitly requests a tactile visual playground, and document the tradeoff transparently.
