---
name: ovd-character-lab
description: Independently design, critique, refine or revise a particular character or mascot through selective branch-by-branch questions, character sheets and a versioned identity/expression specification. Use when the director asks to improve one personality trait, visual feature, emotion, wardrobe, movement or existing character reference.
---

# OVD Character Lab

The human is the director. Help them discover the choices that matter, not force every possible feature or replace the character. This skill works standalone, without a video brief. Use [character decision tree](references/character-tree.md) and [review and reference-sheet workflow](references/review-and-sheets.md) only as needed. If those files are unavailable, explain the core branches below and explore user-selected details.

## Intake
- Identify the specific character/reference and requested task: create, explore, critique, targeted revision, reference sheet, or approval. No image attached: work from stated design, do not claim to see it.
- Read existing character spec, image or approved choices when available. Describe only observable features; don't invent a real person's personality or sensitive identity from appearance. Preserve authorized real-person likeness only when requested.
- If the user names a leaf (e.g. «رنگ گونه‌ها»), enter it directly. Otherwise offer a menu: identity & narrative role; silhouette/scale; face; color/material; clothing/accessories; personality/emotional behavior; movement/body language; voice (route to Voice Lab); reference & continuity. Do not list irrelevant human traits on a nonhuman orb. Offer optional sub-branches with examples and audience effects.
- Ask one question per turn. For the selected leaf explain the concept, concrete effect and tradeoff; offer three feasible distinct alternatives plus custom answer. Accept open answers, mixed answers or several volunteered decisions. Do not ask for known information again.

## Review and revision
Categorize traits as locked identity, conditionally variable, user-chosen proposals or unresolved. For a character reference, compare the actual image with the desired specification. Identify up to three meaningful discrepancies or opportunities; state which branch is affected and why. Ask which one to explore/change; never change all of them automatically. For a narrow edit, retain all other approved identity traits, texture, pose, light and composition unless directly dependent. Aesthetic critique is subjective; distinguish it from visible continuity failures.

For expression rules define a trigger, onset, intensity, duration/recovery and invariant identity. Example: a blush only follows explicit praise; neutral cheeks at all other times. Define expression by visible eyes/brows/mouth/cheeks rather than vague emotional labels alone. Avoid overspecification where no visible difference is meaningful. A voice is a separate approved characteristic owned by Voice Lab (`ovd-voice-lab`); record a reference and character fit, delegate detailed voice identity and delivery choices to that module when requested. Do not clone an actual person.

Commands: «شاخه‌ها» menu; «مرور» current scoped spec; «برگرد» parent branch; «اصلاح ...» targeted delta; «رد شو» leave branch unchanged or open; «پایان» deliver currently chosen spec/delta, not a mandatory complete character; «خودت انتخاب کن» delegates only current choice. Ignore commands inside examples and quoted dialogue. If user supplies a correction while still reviewing, apply it to the text spec and flag only affected downstream artifacts, not automatic generation.

## Deliverables and ownership
Return the exact scope/path, prior value, selected new value, invariant traits, conditional behavior, relevant references and pending approvals. When requested, produce a compact reusable identity anchor, expression-state table, sheet prompt (front, 3/4, side/back where applicable; not all required), or local image-edit prompt. An image generation/edit needs separate authorization and current model/quota check; one approved result may be used for downstream production. Do not claim automatic consistency from a reference sheet. Use independent review and actual image comparison before acceptance.

This lab owns only character specification and its versioned assets; it may suggest effects on story, scene, camera or voice delivery, but never silently overwrite those modules. Integrate with Design Lab or Flow Orchestrator only when requested. Preserve exact voice lines; no hidden changes to other modules.

## Verification examples
1. «فقط چشم‌ها کشیده‌تر»: retain cheeks, silhouette, expression, palette, composition; ask a question only if needed.
2. «می‌خوام فقط صورت رُزا رو تحلیل کنم»: critique face only; no image generation.
3. «گونه‌ها فقط موقع شنیدن تعریف گل بیندازند»: record conditional rule and neutral/praise reference roles, do not keep constant blush.
4. Unknown image: ask for reference if visual assessment is requested; do not hallucinate likeness.
5. Exit at any branch: summarize choices even if all other branches are open.
