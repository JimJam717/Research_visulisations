# Collegiate athletes engaging in activism and perceived support

## Source and deliverable

Eric Martin, Yannick Kluch, Andrew Mac Intosh, and Shelanda Kujala, *Collegiate Athletes Engaging in Activism: Perceptions of Social Justice Causes and Support from Significant Social Agents*, *Sport Social Work Journal* 1, 163–182 (2022). [Publisher site](http://sswj.org)

- **Source version** · [Supplied scanned issue PDF](<../../papers/inbox/Yannick/Collegiete atheltes.pdf#page=1>). 20 pages. PDF p. 1 is the title/abstract cover (stamped `182` top-right); PDF pp. 2–19 correspond to printed pp. 164–181; PDF p. 20 contains Table 3 (stamped `182` top-right). SHA-256 `01C39D4DBCE3960C0E8786521FE327BF721D932B9C5ABBFA342A0A37CB1F6FB4`.
- **Deliverable** · [Read and Explore explainer](<../../outputs/collegiate-activism-support/index.html>).
- **Evidence** · [Checked claims, table values, and discrepancies](evidence.md).

## Reader task and decisions

- **Audience** · General readers, student-athletes, coaches, athletic administrators, and sport social workers.
- **Reader question** · Who among collegiate athletes reports past activism, which issues do they count as social justice causes, and whose support do they actually feel?
- **Reader task** · Compare support ratings from people close to athletes (parents, friends, teammates) against campus staff (coaches, athletic department staff, professors, university administrators), compare activist and non-activist perceptions, and name two limits or reporting discrepancies in the study.
- **Visualization and interaction choice** · Read presents the complete synthesis, overview tables, checked findings, caveats, and exact page locators without JavaScript. Explore provides a common-scale (1–6 Likert and 0–100%) comparison workbench across the 7 social agents, 7 causes, and demographic groups, plus a searchable evidence index and side-by-side finding comparison.
- **Design review** · Built on the project's editorial Read/Explore system (inspired by Unslop, Hairline, Astryx, 21st Dev, and Hallmark): no bracket badges, no uppercase eyebrows, no nested cards, explicit color/border/opacity transitions, zero em-dashes in prose, and common zero/scale-anchored SVG bars paired with full semantic tables.

## Handoff

- **Stage** · Draft built and verified across automated Node checks (`verify_explainer.mjs`) and live browser rendering/interaction review (via `browser` subagent over local HTTP server on December 5–6, 2026). Live screen-reader and 400% browser zoom checks remain untested.
- **Open evidence issues** ·
  1. The sample total is printed as `n = 4,473` in the abstract and Participants prose (PDF pp. 1, 8), whereas Tables 1–3 and the summed past-activism breakdown on PDF p. 8 equal `n = 4,476` (828 activists + 3,648 non-activists).
  2. Table 2 (PDF p. 11) labels its test statistic column `F value` while the table note specifies `χ2 (1, n = 4476)`.
  3. The Results prose (PDF p. 11) states that for nearly every agent athletes reported highest General Support, then Instrumental Support, then Approval for Activism, whereas Table 3 (PDF p. 20) shows Instrumental Support is actually lower than Approval for Activism for five of seven agents (teammates, coaches, athletic department employees, professors, and university administration).
- **Next action** · Open `outputs/collegiate-activism-support/index.html` in a desktop browser with a screen reader (NVDA or VoiceOver) to test live keyboard announcements across the support chart controls, verify `Open PDF` links open to `#page=10`, `#page=11`, and `#page=20`, and complete the manual low-vision/400% zoom pass.

## Checks

- **Passed** · Verified all 20 rendered PDF pages (`Collegiete atheltes.pdf`) visually on December 5, 2026. Automated Node verification (`verify_explainer.mjs`) passed. Live browser review (1280x800 and 360x720 via `browser` subagent) verified 0 console/network errors, 0 horizontal overflow, clean SVG dot/bar spacing with no label overlap or clipping after widening the chart viewBox, keyboard tab switching, Pin & Compare modal, Search filtering, Return to Read focus handoff, and HTTP 200 PDF links.
- **Untested** · Live browser 400% zoom / `forced-colors` inspection, and live screen-reader (NVDA/VoiceOver) testing.
