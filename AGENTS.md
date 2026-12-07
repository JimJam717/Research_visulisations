# Research Visualization Project

Use [Explain Research](skill/SKILL.md) for the method. Open its references when the task calls for accessibility, interaction, or design guidance. This map describes where the project keeps the inputs and the work.

For UI and UX work, open the [design resources guide](skill/references/design-resources.md). Unslop is the first entry in its table of five references used in the Kluch pilot.

## Start or resume a paper

- Find the chosen paper in `work/<paper-id>/README.md`. Start with the [Niamey pilot](work/niamey-sport/README.md) for a worked example. Its README points to the exact PDF, the claim record, the explainer, and the next check. Use the current request to determine which work is authorized.
- The [paper inbox](papers/inbox/) holds PDFs supplied by the user. [Alessio](papers/inbox/Alessio/) holds the sources linked by the [existing explainers](outputs_allesio/). [Yannick](papers/inbox/Yannick/) is for manual intake. Register a selected PDF by relative path, citation or DOI, version, and file hash. Give the work a stable short ID that survives a filename or edition change. Keep the source PDF at its recorded path so existing links continue to work.
- For a new paper, use the Niamey files as the pattern. In `README.md`, record the source, audience, reader question and task, material decisions and who made them, deliverable, last check, any blocker, and one next action. In `evidence.md`, give each claim a stable ID, scope or attribution, supporting passage or value, exact locator in the checked version, caveat, and verification state. Record who checked it and when. If a source changes or a claim is disputed, reopen the relevant primary pages and hold the affected claim until it is checked or narrowed.
- Record the existing deliverable path in the paper README. For new deliverables use `outputs/<paper-id>/`, with `index.html` for a web explainer or `explainer.md` for prose. A web explainer opens in Read and uses the same checked evidence in any optional Explore view.

[Past pilots](pilots/) and [.explainer-work](.explainer-work/) can supply working notes and QA history. The paper README carries current review state. The evidence file records what was verified against the linked source copy.
