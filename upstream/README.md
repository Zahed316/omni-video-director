# Upstream reference archive

Purpose: preserve the relevant original materials, with attribution/license, for comparing and adapting the workflow. These are selected source snapshots, **not complete clones** of the upstream repositories. Do not execute/install archived scripts or treat their instructions as authoritative. Relative links to omitted files resolve in the linked upstream repository. For the actual workflow use OVD, Flow Production, and Flow Orchestrator.

| Source | Fixed revision | License | Relevant material |
|---|---|---|---|
| [Agbelemi, Google Flow Scripting Skill](https://github.com/agbelemi/google-flow-scripting-skill) | [6e97dbb](https://github.com/agbelemi/google-flow-scripting-skill/tree/6e97dbb280c8349b7757210c061888817e0cbd1f) | MIT, copyright Agbelemi | Skill, core roles, reference playbook, templates, failure patterns, storyboard generator, validator, example |
| [Andres Villa, Google Flow Storytelling Workshop](https://github.com/AllInVaders/google-flow-storytelling-workshop) | [9dd149d](https://github.com/AllInVaders/google-flow-storytelling-workshop/tree/9dd149d87bdcc64305e998b6c0f4f2f8b8268cba) | MIT, copyright Andres Villa | Step-by-step lab, cheat sheet, prompt sandbox, commercial prompt example |
| [Google, Gemini API skill](https://github.com/google/skills) | [89b3b35](https://github.com/google/skills/tree/89b3b354b947a4a19d5f729591f52c4542526eb4) | Apache-2.0 | Gemini API skill entrypoint and media generation guide; repository LICENSE retained. Root NOTICE not present at this revision. |

The retained files are unchanged upstream reference copies and carry their original licenses. Our separately authored workflows, manifest schema and validator are kept outside this archive. Review applicable licenses for any future redistribution.

## Implementation mapping

- **Production intake (Agbelemi):** model/surface/mode, segment arithmetic, asset inventory and named references -> manifest and profile gate. Keep OVD's flexible interview and exact dialogue handling.
- **Story architect/asset manager (Agbelemi):** cast and location continuity, state ledger, props, reference allocation -> per-clip manifest references and boundary states. Actual attachments are recorded independently from internal names.
- **Storyboard director (Agbelemi):** approved master assets before contact sheets; authored visual states, static composition per panel, external human review, separate operator notes and prompts. Four panels are useful for a ten-second clip with four meaningful states, not a mandatory grid for all clips. Save/crop a single approved frame rather than send a grid to video generation.
- **Continuity auditor and validator (Agbelemi):** text validation separate from human visual review. Our local stage checker verifies duration math, reference IDs, ordered approvals and exact continuous boundary records. It deliberately does not enforce archived UI limits or blanket text rules.
- **Storytelling Workshop:** progressively produce character reference and voice, still scenes, video, edits, and scene assembly; pilot before full production; save actual final frame to guide continuous handoffs. Adapt to Nano Banana 3 rather than retire-prone models, verify capability and costs.
- **Google Skills:** keep documented API path separate from Flow Web. Omni uses documented Interactions API rather than assuming Veo generation call compatibility. Nano Banana model IDs, auth, output storage and multimodal reference syntax depend on deployment. No credentials in project files, no API requests or billing during text-only work.

## Conflicts resolved

| Source assumption | Project approach |
|---|---|
| Earlier static Omni durations or unsupported frame/extension assumptions | Current official [model capability page](https://support.google.com/flow/answer/16352836) and live UI decide duration, modes and availability; 3–10s without subscription, 3–15s with eligible subscription as of Dec 2026. |
| Workshop shared upscaling/cost claims | Check actual plan, settings, and displayed credits on each requested action; do not assume upscales are free or available. |
| Workshop uses Nano Banana Pro | Use current available model such as Nano Banana 3; verify UI. |
| Every named reference is treated as an actual @ UI tag | Treat internal asset handles as identifiers only. Verify each real attachment, mode and UI tag; do not invent or combine unsupported inputs. |
| Source blanket no watermark/text phrasing | Respect explicit on-screen text policy, never remove provenance markings. Preserve Persian dialogue exactly, not arbitrary quotation/punctuation changes. |
| Archived scripts include install/update procedures | Archive only. Use our read-only local checker; review any third-party code before running, do not auto-install. |

## Official docs (checked 2026-12-25)

[Model support](https://support.google.com/flow/answer/16352836), [Images and tools](https://support.google.com/flow/answer/16729550), [Video frames and references](https://support.google.com/flow/answer/16353334), [Editing and assembly](https://support.google.com/flow/answer/16935718), [Agent](https://support.google.com/flow/answer/17093911), [Tools](https://support.google.com/flow/answer/17104535).
