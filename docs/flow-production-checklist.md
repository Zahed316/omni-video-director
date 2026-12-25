# Google Flow production checklist

## A. Set up: zero-render work
- [ ] User-approved brief, all 11 OVD decisions, duration and aspect ratio.
- [ ] Confirm actual model variant, generation mode, resolution, duration, output count and account availability; verify currently displayed cost and image quota separately.
- [ ] Choose authorized visual and voice references, clearly map internal handle to actual Flow asset; project names and labels are not evidence of attachment.
- [ ] Verify approved visual anchors, props and set geometry. Do not upload sensitive images, passwords, account screens or personal documents in public repo.
- [ ] Write self-contained shot prompts, exact dialogue and storyboard still descriptions; run local checks. A text-only result does not count as a generated/approved storyboard.

## B. Images, then video pilot
- [ ] Authorize one intended asset generation or edit with visible settings; avoid extra output count. Nano Banana 3 makes still references, Omni makes video.
- [ ] Review actual generated images; preserve version and actual asset ID, distinguish neutral and expression variants. Obtain meaningful user approval for design.
- [ ] Prepare each storyboard as authored visual states; use smallest useful panel count, separate image-generation prompt and operator notes. Crop/prepare single approved frame(s) only when appropriate.
- [ ] For scenes where timing/movement is uncertain, make a simple timed still-board/animatic or approved motion reference before video; skip unnecessary previs for straightforward scenes.
- [ ] Validate attachment support for actual chosen mode. Current Flow voice reference feature is Ingredients-only; no silent mode changes.
- [ ] Check the six-clip workload and display cost estimate. Ask for explicit pilot generation if not already given. Prefer a representative risky scene first; no batch until pilot viewed/listened to and accepted.
- [ ] Complete `templates/pilot-review.md` on actual pilot media; require review evidence, not a mere score.
- [ ] Inspect each accepted result for story, expressions, identity continuity, timing, private data, undesired additions and intelligible Persian dialogue. If rejected, correct the specific issue; do not regenerate endlessly.

## C. Edit, deliver, version
- [ ] Preserve originals, label accepted take IDs, assemble in approved order. Use hard/match cuts where specified; fade only at authored moments.
- [ ] Add exact Persian subtitles and feature titles in post if approved; validate timing, Persian shaping, screen margins and contrast.
- [ ] Verify total duration, aspect, actual video and audio, and final export. Record verified costs and pending constraints. Publish only under explicit scope. Public sample only after approval and privacy inspection.

## Official sources
[Flow model support](https://support.google.com/flow/answer/16352836), [Images and image tools](https://support.google.com/flow/answer/16729550), [Video, Frames, Ingredients and voices](https://support.google.com/flow/answer/16353334), [Scene assembly](https://support.google.com/flow/answer/16935718), [Google Flow metadata and project management](https://support.google.com/flow/answer/16935308), [Gemini Omni 1.2 Flash model](https://docs.cloud.google.com/gemini/platform/models/gemini/omni-1-2-flash), [Prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide), [Google Nano Banana 3 release](https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-nano-banana-3/).

Check current Flow UI whenever production starts. No assumed pricing or quota. Cloud API limits are not automatically identical to the Flow UI.
