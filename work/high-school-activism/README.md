# High school athlete activism motivations and opportunity structures

## Source and deliverable

Yannick Kluch, Lillian B. Feder, Tarkington J. Newman, Travis R. Scheadler, Eric M. Martin, and Andrew MacIntosh, *"Your Voice Is Power!" Examining Motivations and Opportunity Structures for High School Athlete Activism in U.S. Interscholastic Sport*, *Sport Management Review* 28(2), 303–327 (2025). [e-Publications@Marquette record](https://epublications.marquette.edu/comm_fac/636)

- **Source version** · [e-Publications@Marquette accepted manuscript PDF](<../../papers/inbox/Yannick/_Your voice is power!_ Examining Motivations and Opportunity Stru.pdf#page=1>). 28 pages. PDF pp. 1–3 are repository cover and title pages; main text runs PDF pp. 4–23 (no printed journal pagination); references and footnotes run PDF pp. 24–28. SHA-256 `CCF227CDBCC12819D7B402E2561469930304ADEA3B1D7C9FF4101F165BF91FC5`.
- **Deliverable** · [Read and Explore explainer](<../../outputs/high-school-activism/index.html>).
- **Evidence** · [Checked claims, participant roster, and caveats](evidence.md).

## Reader task and decisions

- **Audience** · General readers, high school athletes, coaches, teachers, athletic directors, and parents.
- **Reader question** · What pushes high school athletes to speak up as activists, and which supports around school and sport help turn concern into action?
- **Reader task** · Compare one personal motivation (such as lived exclusion or platform responsibility) with one opportunity structure (classes, sport, close relationships, or community culture), trace which of the 12 interviewed athletes appear in each theme, and explain why this study cannot measure how common activism or supportive high schools are nationally.
- **Visualization and interaction choice** · Read presents the complete explanation, a summary table of the 12 interviewed athletes (Table 2), all seven thematic findings plus the sample/method check with study boundaries, and PDF page links without JavaScript. Explore provides an interactive Theme map (Radial/Grouped network with keyboard navigation), a 12-Athlete Roster cross-referencing Table 2 details with quoted themes, and a searchable Evidence index plus side-by-side comparison.

## Handoff

- **Stage** · Draft built and verified across automated Node checks (`verify_explainer.mjs`) and live browser rendering/interaction review (via `browser` subagent on December 5–6, 2026). Live 400% zoom and live screen-reader checks remain untested.
- **Open evidence issue** · The summary prose on PDF p. 12 lists `disability inclusion (n = 3)` and `racial justice (n = 3)`, whereas Table 2 (PDF pp. 10–12) lists disability inclusion under 2 participants (Oliver and Parker) and racial justice/antiracism/DEI across 5 participants (Amanda, Ezra, Josiah, Marko, Willow; 3 if counting single-focus racial justice alone). Both descriptions are reported separately.
- **Next action** · Verify `outputs/high-school-activism/index.html` in a live desktop browser with a screen reader, test `Open PDF` jumps to PDF pp. 10–21, and check 400% zoom / 320px reflow.

## Checks

- **Passed** · Extracted and read full 28-page PDF text on December 5, 2026. Automated Node verification (`verify_explainer.mjs`) passed. Live browser review (1280x800 and 360x720 via `browser` subagent) verified 0 console/network errors, 0 horizontal overflow, clean Radial (71%) and Grouped (72%) Theme map layouts with zero node overlap or clipping, unbroken `(n = 10)` labels, keyboard tab switching, Pin & Compare modal, Search filtering, Return to Read focus handoff, and HTTP 200 PDF links.
- **Untested** · Live 400% zoom / `forced-colors` inspection, and live screen-reader (NVDA/VoiceOver) testing.
