# Research Visualizations

Interactive, evidence-led explainers that make research on sport, activism, forced migration, identity, and society easier to explore.

## View the projects

When GitHub Pages is enabled, open the project site (`index.html`) or share a researcher-specific hub page directly:

- `index.html` — Central hub linking all collections.
- `yannick.html` — Collection page for Prof. Yannick Kluch (`outputs/`).
- `alessio.html` — Collection page for Prof. Alessio Norrito (`outputs_allesio/`).

## Run locally

Open `index.html`, `yannick.html`, or `alessio.html` via a local static file server (recommended so browser navigation and relative PDF links match GitHub Pages). No build step is required.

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
