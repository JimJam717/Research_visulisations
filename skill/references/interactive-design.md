# Designing the optional Explore view

Use this guide when a reader benefits from manipulating a comparison or tracing a relationship, or the user asks for two views. Describe the selection, what changes and what the reader can learn. For one exact lookup or a short explanation, a table or paragraph in Read may already complete the task.

## Connect the views

1. **Author the evidence once.** Give each finding, excerpt or estimate a stable ID. Record its attribution, relationship or units, source location, caveat and any uncertainty or missingness. Generate full Read markup from that record at authoring time, or use the semantic Read markup itself as the record. Enhance those same items in Explore. A reader can trace an account or compare two named cases using linked sections, a list or a table in Read.
2. **Make the choice inexpensive.** First open shows Read. A labeled “Explore interactively” link can open a separate locally packaged view at the same evidence ID. In one document, a small local control can activate an optional view. Fetch or initialize heavy scripts, media, layouts and data only after opt-in. Preloading, hidden iframes and a large bundle embedded in the initial HTML still cost the reader bytes. If a single file is required, keep its enhancement lightweight. Package essential styles locally and avoid reliance on preview-injected tokens or a Tailwind CDN.
3. **Preserve the reader's place.** Provide a visible “Return to Read” action in Explore. Map the active item to its counterpart or nearest meaningful section and place focus at a named heading or control there. Keep the inactive view out of the tab and reading orders. An ordinary selection should retain focus on its trigger unless the action explicitly moves the reader. Announce meaningful selection, filter, empty-result and comparison changes concisely. When scripts are unavailable, suppress an unusable control or provide a working static destination. If loading fails, keep Read usable and preserve the evidence location.

## Choose patterns by task

The independent source-code audit of the Kluch build identified one evidence model serving a relationship map, a lookup matrix and an evidence inspector. The audit inspected implementation only. Live browser behavior and the accuracy of individual manuscript excerpts were outside that check. The pilot retrospective separately records why the quote-sorting quiz was removed. Carry a pattern forward only when the next paper and the reader's task justify it.

| Reader task | Possible interaction | Evidence and access checks |
| --- | --- | --- |
| Trace who appears under a theme | A map highlights the selected path with stronger strokes. Quiet background lines, compact labels and grouped controls help readers follow the endpoints. | State what **each kind of edge** means, for example “quoted under this theme” or “the authors interpret this theme using this theory.” Label author interpretation separately. Layout, distance, line weight and arrows must not suggest unsupported prevalence, order, strength or causation. A linear list must expose the same paths and attributions. |
| Look up a particular case and theme | A matrix cell opens the supporting excerpt in an inspector. | Use named rows and columns. Identify the speaker, passage, caveat and locator together. Distinguish “no excerpt shown for this pair” from a documented absence. Apply the same distinction to empty search results and the static table. |
| Compare two accounts | Offer named pin and clear controls and show both excerpts, each with its own source. A modifier shortcut may supplement the controls. | Define what is being compared. Support taps and keyboard activation, announce which items are pinned, and allow a reader to clear one and continue. Provide the comparison in Read, for example through adjacent, attributed entries under the same question. |

Keep page scrolling and browser zoom available over a canvas. If repositioning or zooming the diagram serves the task, provide explicit buttons and a single-pointer alternative to dragging. Make the same evidence reachable without the canvas at narrow widths and with a keyboard or screen reader. Treat hover previews and pointer-responsive decoration as optional. Verify the round trip, focus, result announcements and resource loading using the [manual acceptance grid](accessibility.md).

## Failures to look for in a working explorer

- A focusable button can still be inert from the keyboard. The audited nodes attached selection to pointer-release and cancellation events. Use the native button's click activation for selection. Cancelled gestures should cancel. Test both Enter and Space, then confirm the intended excerpt actually opens.
- A matrix jump can hide the focused cell, or rebuilding an inspector can detach its active control. After a jump, focus the corresponding visible item. For an in-place update, preserve the existing control or restore focus to its logical successor. Take the next keyboard action to verify the handoff.
- Dimming unmatched nodes leaves search results hard to find without sight. Expose the matching items as a named, operable results list with a result count, a clear empty state and a way to clear the search. Verify the returned evidence after selecting a match.
- Layout names such as “Power Flow” or “Intent vs. Critique” can read as causal pathways or rankings. If a spatial arrangement is editorial, identify it as a reading aid and state what position means. Omit an ordering when its implication cannot be justified.
