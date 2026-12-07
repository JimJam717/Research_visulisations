# Design resources used in the Kluch pilot

The pilot agent reported using all five resources to redesign a map of athletes, quotations and themes. For another paper, first choose a display that lets the reader answer their question using the available evidence. Work within the project's existing design system where one is available.

| Resource | How the pilot used it | When the idea transfers |
| --- | --- | --- |
| [Unslop](https://github.com/heydamir/unslop) | Removed bracket markers such as `[!]`, shortened node labels and separated controls. | When a reader has to decode a symbol or hunt for an action, give it a plain label and place related controls together. |
| [Hairline](https://github.com/lucasmarkes/hairline) | Used quiet strokes for background connections, stronger strokes for the selected path and pointer-responsive lines as decoration. | When a reader selects a relationship, make its endpoints easy to follow. Name the same connection in text and keep it available by touch and keyboard. |
| [Astryx](https://github.com/meta/astryx) | Used the Matcha palette and named color tokens for surfaces and borders. | Use the project's color roles consistently across the evidence, controls and selected state. Include essential styles in standalone HTML so those roles render outside the preview. |
| [21st Dev MCP](https://github.com/21st-dev/magic-mcp) | Informed segmented controls, search, side-by-side comparison and an inspector for the selected item. | Use search when readers need to find a named item, or comparison when they need to inspect two accounts together. Keep the passages, labels and source locations usable on a narrow screen and by keyboard. |
| [Hallmark](https://github.com/Nutlope/hallmark) | Guided the design audit. The agent removed decorative labels, limited transitions to named properties and explored Atelier and Cobalt palettes. | Check whether each label helps the reader navigate or interpret evidence. If motion explains a change, respect reduced-motion preferences and keep the result legible at rest. |

The pilot removed its quote-sorting quiz after feedback that readers wanted to explore the accounts. Retain an interaction when it helps the reader complete the paper-specific task. The palettes, layouts and controls above are examples to draw on.
