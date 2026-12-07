---
name: explain-research
description: Turn an academic paper into a source-traceable, accessible explainer for a public audience. Use when adapting research into reader-led prose, tables, visualizations or interactive experiences.
---

# Explain research

## Start with a reader's question

Identify the audience and one question in their own terms. Pair it with something a reader should be able to do after using the explainer, such as comparing two outcomes, tracing how a particular opportunity arose, or telling which explanation the evidence leaves open. Use the user's format and scope. When you choose the question yourself, make the choice visible in the deliverable.

## Decide what the paper can answer

Read the primary paper's methods and relevant results, including captions, row and column headings, footnotes and corrections affecting the finding. Use the paper itself to check an existing adaptation. If full text is gated, check for a supplied copy or an openly available author manuscript. If only the abstract is available, label any abstract-level overview accordingly. When the reader's task depends on details you cannot verify, ask for the full text or relevant pages before presenting those details.

Check extracted passages against the page in reading order, especially across columns, page breaks and tables. For scans, use OCR as a draft and verify the passages, symbols, values and attributions you will use against the page image. Seek a legible version or qualify what you can establish if extraction remains garbled.

For each finding, record a stable identifier, the plain-language answer, supporting evidence, attribution, a precise locator and the caveat that changes its interpretation. Carry the locator and caveat into the reader's view. A table number plus row and column, or a page plus subsection and participant identifier, will usually get the reader closer than a DOI alone.

Cite the version you inspected. When a repository cover shifts pagination, give both the printed and PDF viewer page for the passage, for example “manuscript p. 13 (PDF p. 15).” If passages or totals conflict, identify the discrepancy where it affects the answer and qualify the claim.

- For interviews and observation, distinguish the speaker's account, a pattern the authors identified, and your interpretation. Attach each example to its speaker and setting. Leave an individual's unreported traits unspecified even when subtracting group totals suggests an answer. A speaker can appear in several themes. Identify what the authors classified and whose perspective they heard before describing a person's intent or its impact on others. Join events into a timeline only when the paper connects those events in that order. Code counts, quote counts and the order of themes do not establish prevalence or rank.
- For numerical evidence, identify the unit of observation, population, comparison, denominator and time window. Distinguish observed counts or averages from model estimates. Preserve reference groups, units, direction and relevant uncertainty. Label transformations and check their arithmetic. An imprecise estimate can be compatible with more than one explanation.
- For mixed evidence, explain which part answers which question. Link accounts and measures at the level the study supports. Keep causal language within the design's reach.

## Choose what the reader sees and does

Use Tamara Munzner's *what, why, how* questions in the working rationale. What evidence and relationships are available? Why does this reader want to inspect them? How will the display support that task? A short paragraph can explain one account. A table can support exact lookups. For magnitude comparisons, positions on a common labeled scale usually make differences easier to judge than areas or color intensity. Draw connections, intervals or changes over time only when their meaning is supported. Preserve zero when bar length represents magnitude.

Before adding an interaction, finish this sentence with concrete nouns and verbs: “The reader selects ___, which changes ___, so they can tell ___.” Explain the benefit over showing the material together. Skip a control that only makes the reader click through an argument. Choose a useful initial view and let readers go directly to a question or comparison where that serves their task.

Apply the same test to extra modes. A quiz fits a reader who wants to practise identifying a pattern. A reader tracing evidence may just need to select a passage and see which themes it supports. Name the control for the action the reader can take.

## Deliver the reading experience

Lead with the answer in everyday language. Explain a specialist term when the reader first needs it. Use type size, weight, spacing and consistent placement to connect the question, finding, evidence and caveat. Keep that sequence meaningful when read aloud or in one column. Use short sections and descriptive labels so a reader can pause, skim or return without losing their place.

For web explainers, open in **Read**. Deliver the complete, lightweight explanation as semantic HTML with local essentials. With JavaScript disabled and third-party assets blocked, a reader must still be able to answer the question, inspect the supporting values or passages, compare the relevant cases, understand the caveats and trace each finding. Read the [accessibility and acceptance guide](references/accessibility.md) for the relevant formats and checks.

When exploration helps with the reader's task or the user asks for two views, offer **Explore interactively** as an explicit choice. Build Read and Explore from the same source-checked evidence record. Both must support the same essential findings, evidence, caveats, source locations and reader tasks. Defer heavy resources until selection. Make the switch reversible at the corresponding item or section, with logical focus. Use the [interactive design guide](references/interactive-design.md) to choose the interaction and handle the switch or a failed load.

Follow the requested or existing design system. When refining visual hierarchy, diagram connections or controls, consult the optional [design resources used in the Kluch pilot](references/design-resources.md).

## Try the reader's task before delivery

Perform the task on the finished output and give the answer it actually supports. Reconcile displayed evidence with the original locations, including signs, labels, rounding, attributions and exceptions. Exercise each distinct state and check its controls, takeaway, equivalent text and source together.

For web delivery, use the manual acceptance grid in the accessibility guide. Record automated checks separately from observed task completion and real assistive-technology use. Report gaps. Revise the skill when an observed failure or reader feedback warrants it.
