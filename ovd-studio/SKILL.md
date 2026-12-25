---
name: ovd-studio
description: Route a modular human-directed video project to independently invokable OVD story, character, voice, design, prompt, production, and reporting skills. Coordinate scoped inputs/outputs without merging their data or taking unrelated decisions. Use for the overall toolkit, selecting an appropriate module, or resuming a project.
---

# OVD Studio Core

The core is an index, a module ownership contract, and a router. It does not own creative or production decisions. Run a specific module independently where possible; use the core only for routing or coordinating a project.

| User intent | Module | Owns |
|---|---|---|
| Story, scenario, hook, dialogue, narrative revision | `ovd-story-lab` | story/scene beats and exact lines |
| Character creation, critique or one-property revision | `ovd-character-lab` | character specifications, invariant traits, expression rules, reference requirements |
| Voice direction, performance, pronunciation, language, lip-sync or dubbing | `ovd-voice-lab` | voice signature, per-line delivery, spoken language and audition acceptance |
| Explore a selected craft branch, e.g. action, scene, camera, optics, style | `ovd-design-lab` | scoped craft decisions by dimension / scene / shot |
| Quick interview and final copy-ready prompts | `ovd` | interview and prompt package compiled from selected decisions |
| Thorough all-dimension review | `ovd-deep-director` | confirmation ledger for eleven dimensions |
| End-to-end staged coordination | `flow-orchestrator` | execution gates and next step |
| Flow native capability and tool selection | `flow-tools` | offline provider catalog, tested workflows and prerequisites; no creative decisions |
| Actual Flow assets, boards, clips and edits | `flow-production` | verified production assets, provider settings, QA and export |
| Decision history, progress, provenance, cost and report | `ovd-production-log` | append-only event history and reports |

Load only the selected module's skill and relevant references. If user requests a single property, route directly to that owner. Do not initialize unrelated skills, re-interview, or start production. Explain available routes and effects if user is uncertain. Modules may propose dependency changes; users approve the changes in the affected owner. Never overwrite another module's accepted decisions.

Use [module contract](../docs/module-contract.md) when coordinating files; if unavailable, use minimal record {module, scope, path, old, new, status, evidence, dependencies} with unique event ID and time. Handoff accepts data, does not impose a role or grant authorization. Mark dependencies for review, not automatic generation. Maintain source provenance and actual provider capabilities separately. No secrets in repo.

Flow is the current supported workflow; future providers may be connected via documented authorized interfaces. Never assume a model, free API quota or subscription is available without verifying it. The user's role is creative director; the core assists rather than seizing control.

## Beginner navigation
Default to a guided companion: (1) start an idea, (2) continue current project, (3) refine one component, or (4) review/finish. Ask a single high-impact question, explain the term and why it matters, offer a practical recommendation, and indicate the current step and next action. If exploring nested branches, show a breadcrumb like `Character > Face > Eyes`, not the complete inventory. Do not require the user to learn tool names, remember file names, or complete every branch. Always allow back, review, skip, delegate and finish; preserve chosen decisions in state. Advanced users can jump directly to a module or leaf. Use professional workflow case studies in `docs/professional-workflows.md` only as needed; do not make a complex workflow mandatory for a small project.

## Package learning
When a reusable finding or tool emerges, follow [evidence gate](../docs/knowledge-gate.md) and register the source and scoped test evidence before incorporating it into the default path. Prefer small authorized tests and preserve failed/partial findings without treating them as recommendations.
