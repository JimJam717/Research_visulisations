# Research Visualizations

Interactive, evidence-led explainers that make research on sport, activism, forced migration, identity, and society easier to explore.

## View the projects

When GitHub Pages is enabled, open the project site (`index.html`) or share a researcher-specific hub page directly:

- `index.html` — Central hub linking all collections.
- `yannick.html` — Collection page for Prof. Yannick Kluch (`outputs/`).
- `alessio.html` — Collection page for Prof. Alessio Norrito (`outputs_allesio/`).

## Run locally

Open `index.html`, `yannick.html`, or `alessio.html` via a local static file server (recommended so browser navigation and relative PDF links match GitHub Pages). No build step is required.

## Paper review

1. Find the paper in the [paper index](work/_index.md), or copy the [blank README and evidence record](_templates/paper-record/) into `work/<paper-id>/`. Add the source link, the PDF's SHA-256 and viewer page count, and the evidence for the reader's task. Replace `Pending.` with the deliverable link when the file exists. Use `Get-FileHash -Algorithm SHA256 -LiteralPath 'path/to/source.pdf'` on PowerShell.
2. Run `python -I _tools/check_project.py --write-index` after registering or updating a paper, then run `python -I _tools/check_project.py` for the static check. It checks local links in the site and current paper records, exact path capitalization, static HTML IDs and targets, registered source hashes, and PDF page references against recorded lengths where available. The index also lists existing explainers awaiting records. Historical pilot notes are outside this check.
3. Compare the final Read and Explore content directly with the registered PDF. Record which findings, values, attributions, caveats and citations you checked, and perform the applicable tasks in the [accessibility acceptance grid](skill/references/accessibility.md). Use the [review template](_templates/check.md) when you have results. Keep factual, static and accessibility outcomes separate, with any limited coverage or untested items explicit.
4. Run `python -I _tools/check_project.py --fingerprints PAPER_ID` to fill in the review fingerprints when recording a review. The checker flags a changed PDF, deliverable or evidence record so the affected review can be repeated. HTML and Markdown hashes use normalized line endings. After adding or updating a review, refresh the index and rerun the static check.

## Project contents

- `outputs/` contains the six explainers for Yannick Kluch's papers.
- `outputs_allesio/` contains the five explainers for Alessio Norrito's papers.
- `papers/inbox/` contains the source PDFs linked by the explainers.
- `work/` contains paper-specific evidence notes and review handoffs.
- `pilots/` contains pilot artifacts and audits.
- `skill/` documents the project's research explanation method.
- `.nojekyll` disables Jekyll processing on GitHub Pages so files with leading underscores (such as `_Your voice is power!_...pdf`) are served properly.

## Source PDFs and GitHub Pages

`.gitignore` excludes `.explainer-work/` and allows `papers/inbox/` so the relative `Open PDF` links inside each explainer resolve on GitHub Pages. Before making the repository public, confirm you have redistribution permission for each PDF included in `papers/inbox/`.
