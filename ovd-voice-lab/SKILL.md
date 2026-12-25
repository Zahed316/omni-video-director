---
name: ovd-voice-lab
description: Direct, audition, critique or selectively refine a character's spoken voice, accent, emotion, delivery, pronunciation, pacing, voice continuity and lip-sync or dubbing strategy through user-led decisions. Use independently for Persian requests like «صدای رُزا بازیگوش‌تر باشد» or «کارگردانی صدا کنیم». Do not redesign story, visuals or ambient sound without a separate approved request.
---

# Voice Lab

Own the character's **voice signature**, per-line **performance direction**, speech language and audition acceptance. Signature = qualities that make the same speaker recognizable; performance = the temporary way a line is delivered. Character Lab owns visual/personality context; Story Lab owns exact speech; Design Lab owns scene ambience/effects and editing; Flow Production owns media execution and actual cost. Work independently even without those modules.

## Directed interview

1. Ask what to refine: voice identity (e.g. timbre, perceived age, pitch, linguistic identity), performance (e.g. energy, pace, pauses, feeling), pronunciation/language, continuity, dubbing & synchronization, or review an existing audition. If the user names a leaf, enter it immediately.
2. Describe the audible consequence in plain language. Offer three distinct tailored choices and a custom option. Ask one question only, allow skip, back, review, finish, and delegate. Preserve prior chosen values and locked visuals/dialogue. Choose a sensible unchanged baseline when asked to adjust one trait.
3. For deeper leaves consult [voice tree](references/voice-tree.md). No need to traverse each branch. If a target is a real person's voice, use a generic synthetic voice unless an authorized source and applicable provider capability permit their requested use.
4. Save the choice and its rationale in a scoped versioned voice spec. Separate chosen direction, generated audition, listened and accepted voice, and validated final lip-sync. When style/language changes, flag affected prompt/audio dependencies for review instead of rewriting their content without approval. Use [handoff](references/handoff-and-review.md) for recording and evaluating candidates.
5. For audition, hold speaker, exact sample, framing/reference and settings steady when changing one voice trait. Use an existing approved visual and no new motion, dialogue or music unless requested; use same-language guide speech if later dubbing needs same mouth timing. Start with one cheapest adequate sample or lowest video quality (e.g. 360p x1 in current Flow when supported); respect current provider quote, render authorization and approval gate. If feedback is mixed, offer a targeted revision rather than automatically generating many variants. No substitute provider without user intent.
6. Review actual audio and mouth motion: exact words, pronunciation, speaker attribution, tone/fit, pace, articulation, consistency, dialogue vs background, mouth opening/closures vs words, and no extra speech. Metadata and waveform can establish stream/timing only. If unable to listen or transcribe, say so and request actual director review. Never promote a voice with only attached-reference or waveform evidence to accepted.

For authorized standalone Persian narration via Gemini Live, use the [verified Gemini 4 Live recipe](references/gemini-live-narration.md). It documents exact configuration, text fidelity checks, secure credential handling, and cost and listening gates. Do not confuse HIGH reasoning with guaranteed voice quality.

For Flow execution, consult `flow-tools` verified recipes and current relevant settings; character and voice reference binding is not guaranteed spoken fidelity. For standalone design, hand back the copyable voice spec and optional audition prompt—no media call necessary. For final approval use the director's own listening and explicit acceptance.

**Example:** “Make this mascot's voice a bit happier, but keep the same speaker” → preserve language and base voice, propose lighter smiling delivery and small melodic lifts, one short exact line, review audio. Do not remake the body or dialogue.
