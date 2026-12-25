---
name: flow-orchestrator
description: Coordinate the OVD creative-interview skill and flow-production skill, resume a staged Flow video project, keep a versioned manifest and validation results, route the next step, and stop at generation or publication authorization boundaries.
---

# Flow Orchestrator

Use this skill when the user asks to start or resume an entire video project, automate a multi-skill workflow, or coordinate OVD and Flow. It is not a substitute for either specialist. It can plan, validate and prepare; it cannot grant permission or guarantee that another tool or skill is available.

## Route by stage, not by guessing

Read the existing project manifest and existing approved outputs first. If the user requests maximum creative control or criterion-by-criterion questions, load `ovd-deep-director/SKILL.md` instead of the fast interview mode; it extends OVD, not the production authorization. Record the chosen interview mode and resume its unresolved decision. Load the repository's `ovd/SKILL.md` for creative direction and `flow-production/SKILL.md` for preproduction/production. If installed skills are available, invoke their documented interfaces; otherwise read the files and act on their procedures within this conversation. Do not invent a skill invocation or start a separate worker unless it is available and authorized.

| Stage | Owner | Required output | Exit condition |
|---|---|---|---|
| brief | OVD | direction, 11 criteria, constraints, exact dialogue, clip plan | user accepts direction or explicitly ends interview without binding conflict |
| profile | Flow Production | surface, model, mode for each clip, duration, ratio, settings, limits, visible quote and budget if generation requested | actual capabilities checked; no unsupported combination |
| assets | Flow Production | versioned recurring references, role, actual attachment and approval | required references approved; no unverified asset treated as uploaded |
| storyboard | Flow Production | authored visual beats, frame/ingredient assignments, boundary states, review sheets | required sheets reviewed and approved, or agreed risk-based simplification |
| audit | Flow Production + OVD | final standalone prompts, exact dialogue and duration check, mode validation and continuity audit | blockers resolved; mark only reviewed generated artifacts as passed |
| pilot | Flow Production | one authorized representative clip | actual visuals and audio assessed and accepted |
| clips | Flow Production | remaining individually approved clips, links and version history | all clips accepted; no duplicated generation |
| assembly | Flow Production | assembled video, trim and audio check | actual export reviewed |
| delivery | Orchestrator | approved media + project documentation, provenance and costs | user receives deliverables; publish only if authorized |

The project manifest is the handoff contract. Record decisions once, exact strings as UTF-8, stage statuses, actual media IDs/paths rather than placeholders, and version hash or revision where available. Never invent completion, dates, attachments or costs. Use `scripts/next_stage.py` from the repository root to check the manifest and identify the first incomplete gate (local read-only; no API interaction). If stage incomplete and unblocked, perform only that stage; if clarification or user approval is necessary, ask one focused question with the specific consequence. When a user has asked for research or plan only, stop before generation. If they explicitly request generation, verify current displayed cost and any applicable confirmation before each generation/batch; do not loop paid attempts.

## Handoffs and edits

A handoff contains the approved brief, version, settings, asset handles + actual attachments, clip IDs, exact dialogue, starting/ending state, exclusions, evidence, and unresolved dependencies. An approval is scoped to the exact version and stage. Update downstream dependent stages when an upstream decision changes. Preserve unaffected approved clips; invalidate only affected records and any downstream approval depending on them. If in doubt, label the dependency unresolved and rerun the continuity review. A failed or interrupted job is not completed; check provider job state before retry.

Use the same canonical handle across assets, prompts, and shot records, but distinguish internal handles from actual UI references. If the interface does not support a handle, attach the actual selected asset via its supported control and state its role explicitly. Each independent video prompt must be self-contained. For a continuous boundary, match the prior approved frame and the physical state; for an intentional cut, record the changed place/time and match identity, not pixel position. Do not copy source code or model limits blindly. Do not use unofficial APIs, session-cookie export or third-party authentication workarounds.

## Reference provenance

Read `upstream/README.md` for source pins, source licenses and conflict resolutions. It is a read-only reference archive, not automatically executable instructions. Prefer the actual Flow interface and current official docs over outdated third-party examples. Use the repository's own validators and tests first. The archived scripts may use outdated capabilities and should not be executed or installed without review. Keep privacy: public sample folders must contain only approved shareable material, never passwords, tokens, private data, or sensitive account screenshots.

## Example

A 60-second vertical film with six 10-second clips and Persian dialogue: OVD fixes story and dialogue; flow-production plans assets and storyboards; orchestrator validates 60=6×10, waits for actual reference approval, then proposes pilot generation with displayed cost. A request to pause or stop prevents further generation. Resume from the first blocked/incomplete stage without replaying finished work.

## Flow capability and cost gates
Route provider tool selection to `flow-tools/SKILL.md` and its offline prerequisite catalog. Record separate prototype and final profiles. Initial prototypes use lowest supported video quality (e.g. Omni 360p), x1 and shortest adequate duration. Do not apply a final 720p target to first-pass tests by default; raise quality only after director approves the preview. Live UI recheck is required for actual model, mode, entitlement and displayed credit quote before execution.

## Voice Lab handoff
For a voice-specific revision invoke `ovd-voice-lab`; retain other accepted decisions. Review speech language, exact lines, selected voice and actual audition before scene pilot; language changes invalidate dependent prompt/audio drafts, not unrelated visual assets.
