# White collegiate athlete activists and articulations of whiteness

## Source and deliverable

Yannick Kluch, Emma Calow, Eric M. Martin, Travis R. Scheadler, Andrew Mac Intosh, and Shannon Jolly, *Once You See It, You Can't Unsee It?: Racial Justice Activism and Articulations of Whiteness Among White Collegiate Athlete Activists*, *Sociology of Sport Journal* 40(3), 247–258 (2023). [Boise State ScholarWorks record](https://scholarworks.boisestate.edu/kinesiology_facpubs/226) · [DOI 10.1123/ssj.2021-0189](https://doi.org/10.1123/ssj.2021-0189)

- **Source version** · [Boise State ScholarWorks accepted manuscript PDF](<../../papers/inbox/Yannick/Once You See It You Can_t Unsee It__ Racial Justice Activism and.pdf#page=1>). 45 pages. PDF pp. 1–2 are ScholarWorks cover pages; manuscript pp. 1–43 (with printed line numbers 1–935) correspond to PDF pp. 3–45 (a constant +2 page offset). SHA-256 `BB0BB44AA63A9253A2602694F1B205AA6C395184C73B0F168F7B7D57EE206D92`.
- **Deliverable** · [Read and Explore explainer](<../../outputs/white-athlete-whiteness/index.html>).
- **Evidence** · [Checked claims, participant matrix, and caveats](evidence.md). (Informed by the earlier [Kluch pilot audit](../../pilots/kluch-activism/skill-audit.md) and rebuilt from the primary PDF for the project's Read + Explore standard.)

## Reader task and decisions

- **Audience** · General readers, collegiate athletes, coaches, athletics administrators, and sport sociology students.
- **Reader question** · When white college athletes join racial justice activism, when do their ways of talking about race challenge racial hierarchies and when do they unintentionally reinforce whiteness?
- **Reader task** · Compare how the authors distinguish speech that reinforces whiteness (consciousness and privilege), plays a dual role (empathy), and disrupts whiteness (accountability); trace how the same athletes appear across multiple themes; and identify the methodological caveats and sport-tally discrepancy.
- **Visualization and interaction choice** · Read delivers the plain-language answer, a full 12-athlete cross-theme table (marking unreported individual traits as *Not specified* rather than deducing them by subtraction), six checked finding cards, and dual `MS p. (PDF p.), lines` locators without JavaScript. Explore provides a Theme map (Network), a keyboard-accessible Athlete-Theme Co-Occurrence Matrix showing which athletes appear across multiple frames, and a searchable Evidence index with side-by-side comparison.

## Handoff

- **Stage** · Draft built and verified across automated Node checks (`verify_explainer.mjs`) and live browser rendering/interaction review (via `browser` subagent on December 5–6, 2026). Live 400% zoom and live screen-reader checks remain untested.
- **Open evidence issue** · The Methods sport tally on MS p. 13 (PDF p. 15) sums to `11` (`4 + 2 + 1 + 1 + 1 + 1 + 1`) and omits basketball, even though Brynlee is quoted as a Division I women's basketball player (MS pp. 20–21 / PDF pp. 22–23) and Patrick is described as competing on men's rowing (MS p. 21) and men's crew (MS p. 24). Kept verbatim with exact page locators.
- **Next action** · Verify `outputs/white-athlete-whiteness/index.html` in a live desktop browser with a screen reader, check `Open PDF` links against PDF pp. 14–34, and confirm 400% zoom reflow.

## Checks

- **Passed** · Checked extracted text and dual pagination (`MS p. / PDF p.`) across PDF pp. 1–36 on December 5, 2026. Automated Node verification (`verify_explainer.mjs`) passed. Live browser review (1280x800 and 360x720 via `browser` subagent) verified 0 console/network errors, 0 horizontal overflow, clean 12-athlete table rendering without mid-word breaks, clean Radial and Grouped Theme map layouts, Athlete matrix cell selection, Evidence index search, Pin & Compare modal, Return to Read focus handoff, and HTTP 200 PDF links.
- **Untested** · Live 400% zoom / `forced-colors` inspection, and live screen-reader (NVDA/VoiceOver) testing.
