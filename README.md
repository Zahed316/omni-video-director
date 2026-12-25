# OVD — Omni Video Director

OVD turns a rough idea or an image into a copy-ready Gemini Omni 1.2 Flash video prompt. It asks one question at a time in your language. You can pick one of three tailored suggestions, combine them, or write your own answer. OVD writes prompts only.

## شروع سریع

پس از نصب، در یک گفت‌وگوی تازه بنویسید

> $ovd یک فانوس وسط دریا خاموش می‌شود. ویدئو عمودی و کاملاً بی‌صدا باشد.

اسکیل دربارهٔ تصمیم‌های باقی‌مانده سؤال می‌پرسد. برای نمونه، می‌توانید مشخص کنید که پس از خاموش شدن فانوس، نور یک قایق دوردست دیده شود.

| فرمان | کاربرد |
| --- | --- |
| مرور | نمایش انتخاب‌ها تا این لحظه |
| برگرد | بازنگری آخرین انتخاب |
| خودت انتخاب کن | واگذاری انتخاب فعلی |
| اصلاح نور به نور صبح | تغییر یک جزئیات و حفظ بقیه |
| پایان | دریافت فوری پرومپت با اعلام فرض‌های باقی‌مانده |

خروجی پیش‌فرض شامل خلاصهٔ فارسی، مدت و نسبت تصویر و یک پرومپت انگلیسی برای هر کلیپ است. گفت‌وگوی شخصیت‌ها به زبان اصلی حفظ می‌شود. برای دریافت متن تنها، بنویسید «فقط پرومپت».

## Skill files

Use the [ovd](./ovd) directory as the skill root in a compatible skill loader. Keep its folder structure intact. For manual use, paste the instructions from [SKILL.md](./ovd/SKILL.md) into a new conversation and append your idea.

- [SKILL.md](./ovd/SKILL.md) contains the interview, defaults, example and final checks.
- [agents/openai.yaml](./ovd/agents/openai.yaml) defines the display name and starter prompt.
- [assets/icon.svg](./ovd/assets/icon.svg) supplies the interface icon.

## How it works

The eleven checks cover subject, action, setting, angle and framing, camera movement, optics, visual style, timing, audio, editing and exclusions. These guide the interview. Details already supplied are skipped. For longer ideas, OVD plans linked clips. Timing cues are approximate.

## Try it

> $ovd A paper boat drifts through a flooded kitchen. Ask me one question at a time.

Then try “Keep the camera fixed, make it silent, and finish.” Check that the result preserves the boat, fixed viewpoint and silence.

## References

[Google video prompt guide](https://docs.cloud.google.com/gemini/platform/models/video/video-gen-prompt-guide) · [Best practices](https://docs.cloud.google.com/gemini/platform/models/video/best-practice) · [Gemini Omni 1.2 Flash](https://docs.cloud.google.com/gemini/platform/models/gemini/omni-1-2-flash)

The interview format and shortcuts are OVD design choices. This is an independent skill.

## Agent and production references

Read [AGENTS.md](AGENTS.md) for repository-wide workflow, [directing guide](docs/directing-guide.md) for shot and cinematic craft, [continuity and audio](docs/continuity-and-audio.md) for the visual/audio contract, and [Flow production checklist](docs/flow-production-checklist.md) for verification and rendering gates.

## Multi-skill production pipeline

- [OVD](ovd/SKILL.md) — creative direction, text-only prompts and 11 dimensions.
- [OVD Deep Director](ovd-deep-director/SKILL.md) — deliberate, user-led design decisions for character and all eleven dimensions.
- [Flow Production](flow-production/SKILL.md) — reference assets, storyboard, image/video production and reviewing accepted takes.
- [Flow Orchestrator](flow-orchestrator/SKILL.md) — staged handoffs, resume, approvals, and next-step routing.
- [Upstream reference archive](upstream/README.md) — pinned and licensed selected materials from three projects with explicit reconciliation against official documentation.
- [Example: A Day with Rosa](examples/a-day-with-rosa/README.md) — six-clip, director-approved Persian short film, including the [public video sample](examples/a-day-with-rosa/media/a-day-with-rosa.mp4), storyboards, prompts, and documented production/editing tests.

Run the read-only local validator: `python scripts/next_stage.py examples/a-day-with-rosa/manifest.json`. Run text-only tests: `python -m unittest discover -s tests -v`. Neither command calls Flow or consumes credits.

## OVD Studio — modular directing toolkit

[Core router](ovd-studio/SKILL.md) · [Module ownership contract](docs/module-contract.md) · [Roadmap](docs/ROADMAP.md).

Use [Character Lab](ovd-character-lab/SKILL.md) to review or refine a single character trait; [Design Lab](ovd-design-lab/SKILL.md) to explore any selected craft branch (without mandatory questions); [Story Lab](ovd-story-lab/SKILL.md) for scenario, storytelling, hook and dialogue; [Voice Lab](ovd-voice-lab/SKILL.md) for voice identity, delivery, pronunciation, lip-sync and dubbing; [Production Log](ovd-production-log/SKILL.md) for versioned project decisions, evidence and reports. All independently callable, or coordinate through the router. Every module owns its own data and references. See [Rosa example progress](examples/a-day-with-rosa/production-report.md) and [event log](examples/a-day-with-rosa/production-log.jsonl).

Professional workflow: [real case studies and actionable upgrades](docs/professional-workflows.md) · [pilot review scorecard](templates/pilot-review.md). Beginner users can follow one guided step at a time; experts can open a specific branch directly.

## Verified learning and tool registry
[Evidence gate](docs/knowledge-gate.md) · [Knowledge registry](docs/knowledge-registry.json). New discoveries enter as candidates; only passing, scoped tests permit promotion. Run `python scripts/check_knowledge.py`.

- [Flow Tools](flow-tools/SKILL.md) — offline capability map, native Character/Voice and Shot Explorer recipes, evidence-gated tool selection and lowest-cost first-pass policy.
