# Niamey research explainer audit

## Source verification

The explainer uses the open-access published version by Enrico Michelini and Alessio Norrito, first published 30 July 2025. I read the indexed PDF text from the requested Manchester Metropolitan University copy, checked the methods, Table 1, results, discussion and relevant notes in page order, and cross-checked the extracted table headers, cells and passages against the issue PDF and publisher HTML. The repository copy has two cover pages before article p. 1. The 2026 issue assigns the same article pp. 17–37. [MMU repository PDF](https://e-space.mmu.ac.uk/641206/1/Organised%20sport%20in%20Niamey%20s%20refugee%20sites%20%20a%20multilevel%20analysis%20of%20changes%20between%202019%20and%202022.pdf#page=1) · [Publisher issue PDF](https://www.tandfonline.com/doi/pdf/10.1080/19406940.2025.2529202?needAccess=true#page=2) · [Publisher article](https://doi.org/10.1080/19406940.2025.2529202)

**Unverified source checks.** Direct downloads returned error or challenge responses in this environment. I could read the indexed full text, while attempts to render the PDF or open a live article page from a citation were unsuccessful. The original PDF is linked and its locators are recorded below. The package includes no PDF copy.

| Evidence record | Repository article page → PDF viewer page | Evidence and boundary verified |
| --- | --- | --- |
| [Coaching](index.html#coaching) | §§4.1–4.2, 8–10 → 10–12 | The authors observed football and taekwondo in both periods and describe staff turnover alongside performance-focused sessions. The 2022 taekwondo example is an exception to the recurring pattern of starting over. |
| [Outreach](index.html#outreach) | §4.3, 10–11 → 12–13 | Active recruitment in 2019 and little sport recruitment in 2022. The researcher could not establish the reason for the change. |
| [Programme providers](index.html#providers) | §4.4, 11–13 → 13–15 | Three providers are described, including an intervening NGO whose work was unassessed. The paper also says the provider “changed three times.” The explainer describes turnover and avoids deriving a handover count or dates. |
| [Hamdallaye site](index.html#facilities) | §§4.4–4.5 and §5, 12, 14–15 → 14, 16–17 | Two concrete pitches and one grass pitch built in 2020. More opportunities by 2022, with seasonal or material limitations and partly used capacity. |
| [Pandemic disruption](index.html#disruption) | §3 and §4.5, 6 and 14 → 8 and 16 | Officer 1 (2022) recalled the nearly year-long suspension at the centres. Coach 1’s 2022 account concerned the wider sport sector. |
| [Authors’ interpretation](index.html#continuity) | §5, 14–17 → 16–19 | Coaches’ backgrounds help explain similar sessions. Provider, staff and participant turnover can interrupt continuity. The proposed training and knowledge transfer model was untested. |
| [Study scope](index.html#study) | §3/Table 1, 5–7 → 7–9. §4.3 and §5, 10–11 and 17 → 12–13 and 19. | One complex and two one-month visits. Each visit has about 120 hours in and outside sport, split 60/60 in 2019 and 40/80 in 2022. For 2022, the prose reports four formal interviews and three extended informal resident conversations. Table 1 lists three refugees, one officer and two coaches under interviews and gives no distinct 2022 entry for documents. The explainer follows and identifies the prose for the interview types and the mention of document review in both periods. |

## Reader task and design

The intended readers are general readers and sport or humanitarian practitioners. The opening question asks what changed when sport kept going. A reader can compare what happened in sessions with what happened to the conditions for running them, then trace a claim and its limit.

The available evidence is a set of qualitative comparisons and a few exact fieldwork values. Equal-width year columns align observations by topic, with a linear reading order on small screens. The columns encode visits. The matrix uses no quantitative scale. In Explore, selecting a topic updates the two-visit account and highlights the parts of the explanation that its evidence speaks to: how sessions were run, programme continuity or where residents could play. Each highlighted entry labels the kind of evidence and links to other topics bearing on the same question, where available. The highlighted entries carry no estimates of influence or causality. Readers can also compare two full records. Both views use the same seven HTML evidence records, including the text used for the highlighted connections.

I applied the five design references through plain action labels (Unslop), quiet dividers (Hairline), consistent surface and text roles (Astryx), paired evidence inspection (21st Dev) and a hierarchy with no motion dependency (Hallmark). The semantic HTML and inline CSS carry the full Read experience. A small loader requests the sibling JavaScript file only on opt-in.

## Acceptance checks

Environment was Microsoft Edge on Windows, from the delivered local file URL. Browser input was driven through the developer tools protocol. Screen captures were inspected for the desktop opening, comparison, mobile opening and forced-colors view.

| Check | Status and observation |
| --- | --- |
| Read on first open | **Pass** for local Read. With JavaScript disabled and remote requests blocked, the skip link reached main content. I followed Hamdallaye from the comparison, found the pitches and seasonal caveat, and looked up 40 hours in sport in 2022. The citation dispatched the expected request and browser Back returned to Hamdallaye. **Untested** for successfully opening the live repository PDF in Edge. |
| Mode switch and recovery | **Pass.** Enter at Outreach opened Explore at Outreach and moved focus to the Explore heading. From Coaching I followed the related evidence link to Programme providers and checked focus on the new trace heading. The provider trace connected familiar sessions with a break in continuity and described what remained uncertain. The evidence link focused the full provider record. I compared Coaching with Hamdallaye and checked the source fragment. Space on the Hamdallaye return button moved focus to that finding in Read. I also tested a single selection, a paired selection, the same-topic message and clearing the second topic. Blocking the interactive script left focus and the evidence at Programme providers, with a visible failure message. |
| Keyboard, switch and voice | **Pass** for browser-driven keyboard navigation. Tab, Shift+Tab, Enter and Space reached or activated the tested controls. After returning to Read, Tab reached the matching Explore action. **Untested** with a physical switch or voice input. |
| Touch, motion and sensory load | **Pass** for emulated taps opening and leaving Explore, and the preference for reduced motion. **Untested** on physical touch hardware and for pinch zoom. |
| Low vision and text preferences | **Pass** for 320 CSS-pixel width, 200% base font, forced colors and combined spacing overrides in the tested views. The pages had no horizontal overflow, including with Study scope selected in a comparison. Muted text on the page measured 6.62:1, main control text on the light surface 11.96:1, and the focus outline on the light surface 8.20:1. |
| Nonvisual reading and lookup | **Pass** for Edge’s accessibility tree exposing the named comparison control and selection status. **Untested** with a live screen reader, including spoken announcements and reading order. |
| Specialised content and comprehension | **Pass** for the author’s walkthrough. The topic comparisons and study table expose the evidence as text. The graphic of a pitch is decorative. No formulas, code or media are part of the reader experience. **Untested** with an independent reader. |

Automated checks covered unique active-document IDs, fragment destinations, source fragments, the pressed topic control and the evidence in each of the seven selection states. The highlighted connection text matched its Read record. Read requested no external assets or Explore script on initial load. Opting in requested one local script. Edge reported no unhandled runtime exceptions across the tested interactions.

**Answer from the walkthrough.** Training in both visits focused on sporting performance even though the delivery staff had changed. Outreach, programme providers and facilities changed, and an officer recalled a pandemic suspension between visits. The case illustrates why similar-looking sessions can coexist with interruptions to programme continuity. Two short visits to one complex leave causes and longer-term outcomes open.

