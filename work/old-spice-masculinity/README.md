# Masculinity and the male body in Old Spice campaigns (MA Thesis)

## Source and deliverable

Yannick Kluch, *The Man Your Man Should Be Like: Masculinity and the Male Body in Old Spice's Smell Like a Man, Man and Smell is Power Campaigns*, Master of Arts thesis, Bowling Green State University (May 2014). Advisor: Becca Cragin.

- **Source version** · [Supplied Bowling Green State University MA thesis PDF](<../../papers/inbox/Yannick/MA-THESIS_YKLUCH_2014.pdf#page=1>). 67 pages. PDF pp. 1–7 are front matter (pp. i–vii); main body, conclusion, and works cited run printed pp. 1–60 = PDF pp. 8–67 (`PDF p. = printed p. + 7`). SHA-256 `ACA28E55A51036B44E617CA39F612948C9CE86F9D7C41A1ABBF5FF37CF370BC1`.
- **Deliverable** · [Read and Explore explainer](<../../outputs/old-spice-masculinity/index.html>).
- **Evidence** · [Checked claims, campaign details, and caveats](evidence.md).

## Reader task and decisions

- **Audience** · General readers, media literacy students, and gender/communication researchers.
- **Reader question** · How do two very different Old Spice campaigns (Isaiah Mustafa's deadpan satire and Terry Crews's explosive shouting) end up reinforcing the same narrow ideal of manhood?
- **Reader task** · Compare *Smell Like a Man, Man* (2010) and *Smell is Power* (2012) across target audience, tone, bodily staging, and gender binaries; explain what Kluch means by *homeovestivity*; and state why textual analysis alone cannot verify how viewers interpreted the ads.
- **Visualization and interaction choice** · Read delivers the plain-language answer, a side-by-side comparison table of the two campaigns, six checked finding cards with study boundaries, and `printed p. (PDF p.)` locators without JavaScript. Explore provides a Campaign Comparison Workbench (6 dimensions), a Theoretical Frameworks Explorer (5 concepts including *homeovestivity*), and a searchable Evidence index with side-by-side comparison.

## Handoff

- **Stage** · Draft built and verified across automated Node checks (`verify_explainer.mjs`) and live browser rendering/interaction review (via `browser` subagent on December 5–6, 2026). Live 400% zoom and live screen-reader checks remain untested.
- **Open evidence issue** · On printed p. 4 (PDF p. 11) and p. 42 (PDF p. 49), the *Smell Like a Man, Man* campaign is counted as **eight** spots (matching the 8 titles named in the thesis: *The Man Your Man Could Smell Like*, *Questions*, *Boat*, *Scent Vacation*, *Komodo*, *Fiji*, *Super Fan*, *Did You Know*), whereas printed p. 22 (PDF p. 29) writes "in five out of six commercials in Smell Like a Man, Man." Kept as printed with exact page locators.
- **Next action** · Verify `outputs/old-spice-masculinity/index.html` in a live desktop browser with a screen reader, check `Open PDF` links against PDF pp. 10–61, and confirm 400% zoom / 320px reflow.

## Checks

- **Passed** · Extracted and read full 67-page thesis PDF text on December 5, 2026. Automated Node verification (`verify_explainer.mjs`) passed. Live browser review (1280x800 and 360x720 via `browser` subagent) verified 0 console/network errors, 0 horizontal overflow, clean word-boundary table wrapping at 360px inside `.table-wrap`, Explore tabs (Campaign comparison, Theoretical concepts, Evidence index), Pin & Compare modal, Return to Read focus handoff, and HTTP 200 PDF links.
- **Untested** · Live 400% zoom / `forced-colors` inspection, and live screen-reader (NVDA/VoiceOver) testing.
