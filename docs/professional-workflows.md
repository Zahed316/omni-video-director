# Professional AI film workflow — case studies and practical upgrades

Research date: 2026-12-25. This is a case-based workflow comparison, not proof that one tool always yields cinematic quality. Vendor case studies report their own workflows and may include experimental capabilities not generally available.

## Real production patterns

| Case | Observed professional method | Apply to OVD Studio |
|---|---|---|
| Google I/O 2026, Timmy TPU / TPU Training Day, Laurie Rowan and Nexus Studios | Performance and camera were blocked using puppetry and simple 3D animation; Nano Banana created matched first-frame variants, then Gemini Omni and experimental tools combined these with base motion. | Start with physical performance/shot blocking and a design anchor. Optional cheap previs/animatic before costly generation. Check approved first frames and motion; don't claim experimental feature access. |
| Google I/O 2026 speaker title cards | Ingredient reference sheets, storyboard variations, prototype motion in Flow, compositing and time remapping. | Approved character/prop references + storyboard + one pilot + deliberate post. Motion and final polish are separate from prompt writing. |
| Google DeepMind / Primordial Soup, ANCESTRA | Filmmaker script and storyboard artist; reference photos informed aesthetic prompts, concept art established look, images led to video. Difficult camera move was planned with a virtual model and recorded draft motion; editorial/VFX blended shots. | Use a visual bible, separate source/reference roles, a motion previsual only when a shot needs it, and independent editing/quality review. |
| Google Flow Sessions artists | Some artists built their own visual reference collections; others used practical software and styling outside Flow to shape continuity and expressive intent. | Keep project assets approved and reusable; use provider adapters later where needed, instead of expecting Flow to do everything. |
| Adobe MAX 2025 Generative AI Film Festival | Actual teams used writing, boards, approved references (with permission for personal images), visual/motion testing, editing and hybrid work. Six directors approached the tools differently. | Preserve one project workspace, clear user approvals, iterate particular components, then edit and deliver. |

Sources (first-party case studies): [Google I/O 2026 creative workflows](https://blog.google/innovation-and-ai/technology/ai/io-2026-google-ai/), [ANCESTRA behind the scenes](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/ancestra-behind-the-scenes/), [Flow Sessions](https://blog.google/innovation-and-ai/models-and-research/google-labs/flow-sessions-artists-lessons/), [Adobe festival](https://blog.adobe.com/en/publish/2025/10/29/how-shorts-for-generative-ai-film-festival-max-2025-were-made), [Adobe video production](https://www.adobe.com/creativecloud/video/production).

## Comparable open workflows, not independently benchmarked
- [Narrascape](https://github.com/zh683/narrascape): inspectable stage graph, shot contracts, QA/rework; README explicitly states real-project benchmark gate not yet met.
- [OpenMovie](https://github.com/OpenMovieLabs/OpenMovie): project/creative conversation/history layout, nine stages and render traceability; evaluate before installation.
- [Framewright](https://github.com/raydeStar/framewright): immutable approved versions, pinned feedback, selected frames and editorial timeline; Windows-specific implementation.
- [Continuity Studio](https://github.com/momorzq-oss/Continuity-Studio): local-first story bible, character/sequence state, attempt history and manual review; no claim that its automation or our toolkit has rendered a production film.

Use these as design references; no tool installation or external provider calls merely from reading this report.

## Adopt now, stage later
1. Beginner-friendly entry: show where user is, which creative decision they own, and one next action. Offer exploration only if desired. Hide full catalog until requested.
2. Establish original intent and visual bible; collect explicitly selected reference assets, not an unreviewed full image set. Character Lab and Design Lab handle this.
3. Story/shot planning: each scene has a visual purpose, readable action, physical end state, and exact dialogue. For complex motions, make a simple timed static storyboard/animatic or motion rehearsal before rendering. Do not generate filler boards; use stills when they lower risk.
4. Editorial rehearsal: put stills on the intended timeline and test spoken timing in the agreed language; note weak or redundant story beats. A silent text/board rehearsal has zero video renders; actual audio generation needs authorization if used.
5. Controlled pilot: choose the riskiest representative clip (in this project, a speaking small orb with stable face and reference voice). Approve plan, inspect model/mode and displayed cost, generate one take when authorized, then view/listen and fill the scorecard. No batch until it works.
6. Shot-level review/rework: only revise the failed criterion; protect approved unaffected shots; retain versions, notes and actual cost. Verify the final cut, RTL subtitles and factual/privacy claims before delivery.
7. Later desktop/web application if the pilot merits it: three panes (project tree, guided director conversation, selected assets/revisions and decisions). Keep the underlying file contract portable; provider adapters behind documented APIs. Do not tie success to having a complicated frontend.

## Practical application to A Day with Rosa
Keep approved neutral/blush designs separate; review expression variations in Character Lab only if requested. Add a simple storyboard/animatic pass to check framing and dialogue time. Select one representative shot and review the exact product shot, especially small expressive features, pronunciation رُزا, and fixed voice. Confirm Flow account options/cost first. Compare proxy stills, final shot, audio and actual timings; later test the C03→C04 cut. Avoid broad automation, paid parallel batches, adding APIs or making the user traverse all branches before a usable output exists.

No new generation or purchase resulted from this report.
