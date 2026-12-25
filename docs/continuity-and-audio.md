# Continuity, emotion, audio and captions

## State ledger
For each clip record start/end: identity reference/version, expressions, location, time, prop state and occupied hands, orientation, camera side, focus, movement direction/speed, lighting, and current sound. At a continuous boundary, compare both states and reconcile discrepancies before rendering; for an intentional cut, state what changes and preserve relevant identity and spatial cues. An independent generation has no guaranteed memory. Use actual approved references rather than only "same as before."

## Performance and timing
Plan action → spoken request → reaction, not three unrelated events. For a ten-second clip, 0–2s establishment, 2–8s dialogue, 8–10s reaction can work as a planning rhythm. Read the actual dialogue at natural delivery; if lines do not fit, propose a shorter line or extend the clip if supported and approved. Do not drop or translate user-supplied speech secretly. Preserve Persian Unicode exactly after intentional edits, including diacritics (رُزا), half-spaces, punctuation, and speaker attribution. Keep no extra dialogue; animate mouth/eyes/brows naturally, blink gently, and make the listening character react with silence rather than speaking twice. Reserve special expressive changes for the story beat chosen by the user.

## Voice references and modes
A fixed synthetic voice is a reference, not a guarantee of matching timbre or pronunciation. In current Flow documentation the voice-reference feature operates in Ingredients mode, not Frames. For voice continuity on multi-clip projects, prefer Ingredients with appropriate approved references and an intentional cut when selected. If exact first/last frames are required, inspect current capabilities and ask whether to rely on matched frames plus a separate approved voice track; do not switch or sacrifice dialogue without user decision. Never claim access to voice presets until present in the account. Voice cloning requires authorized source material. Validate audible words and speaker assignments in actual rendered audio, not only the script.

## Sound design and post
Use scene-specific ambience (quiet home, soft cafe room tone, street air and footsteps) plus synchronized effects. Respect the user's music or silence policy; sound effects must not drown dialogue. Add titles and Persian subtitles *in post* when requested, not by relying on model-rendered typography. Subtitle text must match the final approved dialogue/recording and respect reading time, visual-safe margins and RTL layout. Use exact short feature titles separately from subtitles; avoid exposing sensitive dashboard values. Check audible clarity and relative levels in the actual export.

## Sources
- Google Flow Help, [Create video and voice references](https://support.google.com/flow/answer/16353334) and [Edit videos and build scenes](https://support.google.com/flow/answer/16935718).
- Google Cloud, [Video generation best practices](https://docs.cloud.google.com/gemini/platform/models/video/best-practice): focused short clips, clearly attributed speech and review.
- Adobe, [Sequence shots](https://www.adobe.com/creativecloud/video/production/cinematography/camera-shots-and-angles/sequence-shot.html) and [Video production](https://www.adobe.com/creativecloud/video/discover/video-production.html): continuity, coverage, sound and edit.

Reviewed 2026-12-25. Feature support is version/account sensitive.

## Voice Lab and same-language dub
Use the independent [Voice Lab](../ovd-voice-lab/SKILL.md) for speaker identity, delivery, exact-language choice and audition review, preserving the Story-owned words. If a director intends same-language dubbing, generate the guide dialogue in the intended language with the exact script and actual natural pauses. This is a strategy to improve compatibility, not a lip-sync guarantee; compare the final dub to actual mouth motion and align timing. Keep ambient sounds and dialogue separable where practical; never infer isolated stems from a mixed track.
