# Gemini 4 Live narration (verified 2026-12-26)

Use for standalone Persian narration or a separate spoken voice track, when the director authorizes Gemini API use. This is not a Flow video render, a lip-sync guarantee, or authorization for new spending.

## Provider and prerequisites
- Official [model card](https://aistudio.google.com/docs/models/gemini-4-live), [Live API capabilities](https://aistudio.google.com/docs/live-api/capabilities), [thinking](https://aistudio.google.com/docs/live-api/thinking), [pricing](https://aistudio.google.com/docs/pricing#gemini-4-live).
- Exact model `gemini-4-live`, one live session, configured `thinkingLevel: "HIGH"`, `responseModalities: ["AUDIO"]`, preset `Despina`. HIGH is a reasoning setting, not a guarantee of higher audio fidelity.
- Authorized `GEMINI_API_KEY` supplied securely through environment or an approved secrets store; never paste credentials into prompts, logs, project files or the repository. Do not retain downloaded credentials for reuse. Check official model availability and the project's applicable quota/cost. Stop if API authorization, availability, or access is denied. Do not change IP or bypass an access restriction.
- Python + aiohttp or the official Google Gen AI SDK, WAV/PCM output, FFmpeg or equivalent for post-production. The normal environment network configuration must be used.

## Reproducible request
First query the official authenticated model metadata (no generation); verify the model supports `bidiGenerateContent`. Open the documented WebSocket at `wss://generativelanguage.googleapis.com/ws/google.ai.generativelanguage.v1beta.GenerativeService.BidiGenerateContent`. Send an authorized API-key header and a JSON setup:

```json
{
  "setup": {
    "model": "models/gemini-4-live",
    "generationConfig": {
      "responseModalities": ["AUDIO"],
      "speechConfig": {
        "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Despina"}}
      },
      "thinkingConfig": {"thinkingLevel": "HIGH"}
    },
    "systemInstruction": {"parts":[{"text":"Read only the quoted text in natural Iranian Persian. No additional speech, music, or effects."}]},
    "outputAudioTranscription": {}
  }
}
```

Wait for `setupComplete`. Send one approved passage as a `clientContent` user turn with `turnComplete: true`, including a target duration outside the quoted lyrics-free narration. Collect every audio `inlineData` part and the `outputTranscription.text` in order. With HIGH thinking, check `interactionStatus: IDLE` and turn completion before sending the next passage. Use a bounded timeout; stop on permission/quota refusal or unexpected behavior. Do not infer completion from an intermediate spoken update.

## Evidence and post-production
Five consecutive Persian passages were generated in one session (8.94, 8.58, 9.79, 11.48, 3.66 seconds; raw PCM 24 kHz mono). Output transcriptions matched the approved text, including number formatting equivalence. After trimming low-energy edges, only the first passage needed a small tempo adjustment (1.064×). Speech was normalized and existing music ducked approximately 11 dB; the 46.458-second 720×1280 private MP4 decoded successfully with an unchanged encoded picture stream. The director explicitly accepted the resulting voice. No public media upload was authorized. Actual account billing was not verified; consult current pricing. The TTS output transcription is a content check, not independent human pronunciation verification. The director's listening is the approval gate.

A separate lightweight offline Persian TTS attempt was rejected for poor perceived quality. Do not silently substitute it for the approved voice. For lip-sync, follow the separate synchronization and visual review gate; this test establishes only standalone narration and mixing.
