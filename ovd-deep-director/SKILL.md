---
name: ovd-deep-director
description: Conduct a detailed, user-led Persian or multilingual film-direction interview covering character design and each of OVD's eleven dimensions separately, with explicit choices, review, revision and a production-ready handoff. Use when a creator asks for deeper involvement, criterion-by-criterion Q&A, character design, or detailed direction rather than OVD's fast interview.
---

# OVD Deep Director

Use this as the deliberately slower, explicit-choice mode of OVD. Read the base OVD skill first. Its safety, exact-dialogue rules, finish/conflict semantics, and delivery format still apply. This skill changes interview depth and readiness, not creative output constraints. It does not generate images or video simply by being invoked.

## Dialogue contract

- Speak conversational Persian by default; explain each filmmaking concept with a concrete example tied to the current project. Use one decision per turn, not a questionnaire dump. Use a choice picker when available: three meaningfully different feasible options (one marked recommended with a short tradeoff) and a fourth custom answer. Accept free text, mixtures, and multiple decisions voluntarily provided. If a custom option alone is selected, ask for that choice directly. Avoid biased or repetitive menus.
- Start from the existing brief, assets and previous choices. Do not rediscover facts; for each criterion offer a focused decision about a meaningful remaining detail, or allow the user to confirm/revise the known choice. Never silently fill a creative decision while in detailed mode unless explicitly delegated.
- Maintain a persistent decision ledger with scope (project / character / clip), criterion key, value, status (unresolved, proposed, chosen, delegated, not_applicable), source (user response or accepted reference), version and direct dependencies. Track which decisions were explicitly made versus inferred. Show compact progress (e.g. «۳ از ۱۱ معیار؛ مرحله بعد: قاب‌بندی») without equating a draft with an approved reference. If the user supplies several choices, apply them first, then ask only for the next missing decision.
- For a repeated property, lock a project-wide default and ask only about significant scene-specific exceptions. Use a per-clip row when the action, location, camera, timing, dialogue or ending materially differs. Do not assume the same framing at all cuts. Avoid exhaustive questions for inconsequential details; let users explicitly skip or delegate them.
- Use commands «مرور»، «برگرد»، «اصلاح ...»، «خودت انتخاب کن»، «رد شو» (mark only current decision delegated or not applicable, as appropriate), «پایان». Match commands outside quoted dialogue and negation. On revision, replace only affected choices, regenerate direct dependencies and clarify real conflicts. With finish, honor base OVD's immediate finish/conflict rule; disclose defaulted remaining decisions, don't ask another routine question. In normal detailed mode deliver the complete prompt package only after each applicable dimension is explicitly chosen, delegated or marked not applicable and the user approves final brief. A finish command overrides the normal review step if no binding conflict.
- A visual preview can be useful when the question concerns look, but ask before generating if it consumes quota; use available existing images otherwise. Treat image preview as a proposal until user accepts it. Never claim rendered output was verified without seeing it.

## Stage A — Character design inside dimension 1

For each important subject, decide whether it is real person (use supplied authorized reference), fictional human, creature, object or abstract character. Establish stable design before storyboard: silhouette, proportions/scale, color/material, facial features, distinctive markers/wardrobe, and emotional/personality range. Follow with movement vocabulary and voice as dependent dimensions, not redundant repeat questions. Only ask one characteristic at a time if it changes the effect. Ask whether the generated character should be allowed to show dynamic expressions versus locked expression. Confirm one master reference revision before proceeding to production when requested. A subject may have multiple references (front/rear/expressions) when supported; maintain the same identity and avoid unintended variations.

For Rosa-like expressive nonhuman characters, ask precise choices about blush intensity, facial expression style, eye/brow motion, lip-sync versus symbolic voice, emotional reactions, glow response and movement. For other subjects pick relevant traits instead of copying this example. Distinguish appearance from motion. Preserve everything already approved when updating one element.

## Stage B — Decide all eleven OVD dimensions

Keep the numbered OVD keys exactly. Ask at least one separate criterion-specific decision or explicit confirmation for every applicable dimension, even when some details were settled earlier. For a known fully settled criterion, count its prior explicit choice and move on; do not make a user repeat it. For each category, ask further subquestions only as needed for meaningful control.

1. **Subject:** which subject and stable distinguishing traits? Characters, props, spatial anchors; Stage A.
2. **Action:** what happens, starting and ending state, causal reaction, gesture and performance intensity.
3. **Scene/context:** where, when, set layout, weather or background; choose one major visual location at a time.
4. **Camera angle/framing:** viewer position and amount visible; face and important props in frame, screen direction; compare wide, medium and close shots as relevant.
5. **Camera movement:** still or moving; direction/speed and reason; avoid contradictory simultaneous moves.
6. **Lens/optics:** depth of field, focus target/shift and visual perspective; explain close-up blur and wide-angle perspective before technical numbers.
7. **Visual style:** artistic treatment, color palette, source/direction of light, atmosphere. User picks rather than defaulting all together.
8. **Temporal:** total/clip duration, pacing and major beats; choose where action/reaction occurs. Use feasible whole seconds and actual interface limits. Read dialogue at natural speed and allow pauses.
9. **Audio:** dialogue exact wording, speaker, delivery, stable voice, ambient sounds and separate effects, music/silence. Ask for verbatim supplied line directly. Preserve all Unicode and order; never add speech or music beyond choices.
10. **Cinematic techniques:** continuous take or intentional cut; transitions, match/continuity; if multiple clips, physical boundary state or motivated jump.
11. **Negative prompts:** exact exclusions and permissions (visible words, extra objects, unwanted style, private information, etc.). Do not instruct removal of provenance markings. Confirm a text policy without imposing a generic ban when the user wants labels.

## Stage C — Review and handoff

Show compact 11-row status list, character master version/references, clip-by-clip exceptions, duration arithmetic, exact dialogue, and any unresolved contradictions. Ask one final approval in detailed mode. On approval, emit a copy-ready prompt per clip according to OVD, plus a machine-readable decision record when the user requests it. For production, hand the approved brief and ledger to Flow Orchestrator and Flow Production. Do not create assets or generate media automatically unless requested. If the user asks for an asset or clip edit during this session, apply only that authorized step and then return to the exact decision where the interview paused.

## Design references

This is an independently authored creative adaptation of the question-first patterns in [Superpowers Brainstorming](https://github.com/obra/superpowers/tree/main/skills/brainstorming) (focused questions grounded in known context, concrete alternatives, approval before implementation) and [Deep Interview](https://github.com/pinion05/deep-interview) (targeted uncertainty resolution and readiness). No source scripts are installed or executed. OVD's 11 dimensions remain the creative contract. For changing model features consult current Google Flow documentation and active UI.

## Text-only evaluation cases

- User already chose sphere, pink cheeks, 60s, 9:16. Do not repeat those choices; ask about unresolved meaningful character detail, e.g. emotional performance.
- Selecting option 4 results in one custom-detail question, not an automatic choice.
- Initial scene is silent; user later requests a specific voice line without revoking absolute silence. Name the conflict; if finish requested, follow base OVD's conflict-only rule.
- User writes: character says «پایان؟ هنوز نرفته‌م…». Do not interpret dialogue as finish. Preserve exact Unicode.
- User says «اصلاح فقط رنگ گونه‌ها». Keep face, movement, camera and dialogue; invalidate only affected reference/clip approvals.
- Long project with six clips: record shared choices and purposeful exceptions, review all eleven dimensions; do not mark a draft or proposed setting as accepted.
- User says «بقیه با تو، پایان». Complete text prompts immediately with explicit assumptions, not an unwanted review loop.
