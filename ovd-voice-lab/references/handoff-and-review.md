# Voice Lab: handoff and review

## Versioned voice spec
Record speaker ID, scope, revision, stable identity, language/locale, explicit name pronunciations, temporary performance, exact sample line, candidate voice version (not private provider ID in public files), chosen vs accepted state, owner, evidence and direct dependencies. Preserve historical variants and previous dialogue.

```json
{
  "contract_version": 1,
  "module": "voice",
  "scope": "character:mascot",
  "revision": 2,
  "changes": [
    {"path":"voice.performance","old":"calm","new":"lightly cheerful, subtle playfulness","status":"chosen"}
  ],
  "locked":["character.visual_identity","story.exact_dialogue","voice.language"],
  "assets":[{"id":"@MascotVoice","version":"candidate-02","status":"generated"}],
  "dependencies":[{"module":"production","scope":"voice audition","reason":"verify actual delivery","action":"review"}],
  "provenance":"director chose performance; audible acceptance pending"
}
```

A language change is more than a voice preset update. Confirm intended spoken generation language and dubbing language separately; with same-language lip sync use exact target words for generated video and any later replacement. Preserve previous lines/translations as history and flag affected sound, captions and prompts. Only update Story's spoken script after explicit approval. Do not secretly translate or commit an unreviewed alternate performance.

## Review checklist
| Check | Evidence |
|---|---|
| Speaker identity/fit | actual A/B listening with intended visual and same sample |
| Language and words | listen or transcribe, compare against exact source; name vowel, accent and speaker |
| Performance | warmth, energy, rhythm, pauses, clarity, expression match; subjective director choice |
| Sync | inspect real mouth shapes and listening timing together, especially starts/ends, closures and pauses; review optional dubbed export again |
| Production | valid audio/video track, duration and level measured; no extra voices/music/effects verified by listening; budget quote and provider mode recorded |
| Acceptance | actor/speaker/version and exact requested scope approved explicitly; no unrelated clip/final approval inferred |

When listener capability is absent, mark pending. An AAC track, decodable waveform and visual mouth movements are partial evidence, not proof of correct words or audio quality. Use 1 test at lowest suitable settings before raising quality, and avoid endless automatic retakes.

## Source and execution boundaries
- [Google Flow video/voice references](https://support.google.com/flow/answer/16353334): custom voice from preset and performance, sample preview, voice refs in Ingredients; confirm present UI and quote before execution. [Character bundles](https://support.google.com/flow/answer/16935308) keep audio and visual references reusable.
- [Google Gemini TTS prompting guide](https://docs.cloud.google.com/gemini/platform/models/text-to-speech/prompting-guide): distinguishes voice persona from turn-level style. This motivates our provider-neutral separation; its API schema is not Flow's UI. Do not assume Google API is connected, free or supports any chosen locale without checking.
- [Adobe character performance editing](https://www.adobe.com/learn/adobe-character-animator/web/recording-editing-performances): mouth shapes must match actual audio; inspect and correct timing. Not proof that Flow offers the same editing tools.
- Provider adapters and capability tests belong to Flow Tools / Production / knowledge registry, not this skill. No unauthorized audio uploads, voice replication or music.
