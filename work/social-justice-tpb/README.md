# Student-athlete perceptions of social justice activism (Theory of Planned Behavior)

## Source and deliverable

Andrew Mac Intosh, Eric M. Martin, and Yannick Kluch, *To Act or Not to Act?: Student-Athlete Perceptions of Social Justice Activism*, *Psychology of Sport and Exercise* 51, 101766 (2020). [DOI 10.1016/j.psychsport.2020.101766](https://doi.org/10.1016/j.psychsport.2020.101766)

- **Source version** · [Boise State ScholarWorks accepted manuscript PDF](<../../papers/inbox/Yannick/To Act or Not to Act__ Student-Athlete Perceptions of Social Just.pdf#page=1>). 14 pages. PDF p. 1 is the ScholarWorks cover page; PDF pp. 2–14 correspond to manuscript pp. 1–13 (Table 1 and Table 2 on MS p. 12 / PDF p. 13; Table 3 on MS p. 13 / PDF p. 14). SHA-256 `BC60B36009FE8E440E8B09FF3717D713E168E836C411BD9D7138D3C649CE0CF4`.
- **Deliverable** · [Read and Explore explainer](<../../outputs/social-justice-tpb/index.html>).
- **Evidence** · [Checked claims, regression models, and discrepancies](evidence.md).

## Reader task and decisions

- **Audience** · General readers, student-athletes, coaches, and campus athletics staff.
- **Reader question** · What predicts collegiate athletes' intentions to engage in social justice activism, and do those drivers work differently across race and gender?
- **Reader task** · Trace how adding attitudes, subjective norms, and perceived behavioral control raises explained variance in activism intentions from 5% to 65%, compare how race and gender moderate those predictors, and identify the Table 1 column-label discrepancy and the intention-action gap.
- **Visualization and interaction choice** · Read delivers the complete prose explanation, Model 1–3 regression comparison table, all checked findings with study boundaries, and dual `MS p. / PDF p.` locators without JavaScript. Explore provides a three-tab workbench (`Regression models`, `Subgroup profiles` on a 1–6 scale, and `Evidence index`) plus side-by-side finding comparison.

## Handoff

- **Stage** · Draft built and verified across automated Node checks (`verify_explainer.mjs`) and live browser rendering/interaction review (via `browser` subagent on December 5–6, 2026). Elsevier typeset proof, live 400% zoom, and live screen-reader checks remain untested.
- **Open evidence issues** ·
  1. **Table 1 race column reversal (MS p. 12 / PDF p. 13 vs. MS pp. 5, 7, 13 / PDF pp. 6, 8, 14):** Printed Table 1 places higher means (`5.37`, `5.16`, `4.95`) under `White Athletes (n = 1537)` and lower means (`5.25`, `5.03`, `4.81`) under `Hispanic, Black/African American and Mixed Race Athletes (n = 450)`, which contradicts both the weighted sample totals (`5.27`, `5.05`, `4.84`), the Results prose ("student-athletes of color held higher levels... compared to White student-athletes"), and Table 3 Model 1 (`White: B = -.07**`). Both printed values and the arithmetic/prose conflict are surfaced explicitly; confirming whether the published Elsevier version corrected Table 1 requires checking the publisher record.
  2. **Table 3 printing anomalies (MS p. 13 / PDF p. 14):** `Race × Subjective Norms` prints `B = -.30` with a positive `t = 3.46` and no significance asterisk, even though Results prose states all three race interactions were significant.
  3. **Minor sample prose typos (MS p. 4 / PDF p. 5):** Division percentages sum to `102.5%` (`539 / 2092 = 25.8%`, printed `28.3%`), and male count is printed `937` in prose vs. `938` in Table 1.
- **Next action** · Check the publisher version of record via DOI `10.1016/j.psychsport.2020.101766` to verify whether Table 1's column headers and Table 3's `Race × Subjective Norms` sign were corrected after the accepted manuscript, and test `outputs/social-justice-tpb/index.html` in a live desktop browser with a screen reader.

## Checks

- **Passed** · Extracted full text and visually verified rendered PNGs of Tables 1–3 (PDF pp. 13–14) on December 5, 2026. Automated Node verification (`verify_explainer.mjs`) passed. Live browser review (1280x800 and 360x720 via `browser` subagent) verified 0 console/network errors, 0 horizontal overflow, clean Model 3 SVG bars/readout column with no overlap/clipping, word-boundary wrapping in Evidence index, keyboard tab switching, Pin & Compare modal, Search filtering, Return to Read focus handoff, and HTTP 200 PDF links.
- **Untested** · Live 400% zoom / `forced-colors` inspection, live screen-reader (NVDA/VoiceOver) testing, and verification against the final Elsevier typeset PDF.
