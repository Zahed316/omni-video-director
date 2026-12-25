# OVD Studio roadmap

Current goal: a provider-independent, modular directing workspace with an auditable state and step-by-step flow. Prioritize a verified pilot instead of premature integrations.

| Stage | Goal | Exit evidence |
|---|---|---|
| 1 — Creative tools | Story, character, voice, craft, OVD prompts and review | Independent scoped sessions and versioned choices |
| 2 — Current Flow | Nano Banana/Omni supported UI, storyboard, accepted short pilot, assembly | Actual reviewed outputs; verified model/mode, costs and user approval |
| 3 — Logs and reproducibility | Manifest, immutable events, human report, evaluation fixtures | Resumable project and documented decisions/costs |
| 4 — Provider adapter experiments | Evaluate documented Google/Gemini API model availability, speech/transcription and video/image features; evaluate ElevenLabs or other explicitly selected providers | Verify model IDs, pricing/quotas, auth, regions, terms and capabilities; text-first tests before paid or media actions |
| 5 — Optional integration | Typed tool adapters, safe credential setup and provider-independent assets/tasks | Explicit user authorization, actual tests, cost controls, error handling, retries with approval |
| 6 — Release and reuse | Review export, accessibility captions, public sample and skill package | User-approved output, privacy checks and provenance |

Adapters live outside creative modules. Request authentication using supported secure mechanisms; never paste API secrets or cookies into chat, repo, logs, prompts or examples. Never assume a Google subscription includes API access or that a model is free; check the current documented model and account limits when integration is requested. No new provider is connected or billed by this roadmap.
