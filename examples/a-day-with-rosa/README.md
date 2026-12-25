# A Day with Rosa — video example

**Status: director-approved R03; final 720p delivery completed privately.** The director separately approved public sharing of the 360p example. Documentation and reproducible post-production scripts are available below.

**[Watch or download the approved video example](media/a-day-with-rosa.mp4)** — 58.08 seconds, 9:16, Persian dialogue and subtitles, 360p (4.64 MB). The 720p delivery and raw media remain private.

A 58-second vertical Persian story about a fictional protagonist and Rosa, a small Dot-inspired white blossom. Six planned ten-second scenes move from home to a courtyard-palm cafe and the Chabahar waterfront. The director shaped the character, voice, Balochi outfit, locations, narrative, shot plans, dialogue, and revisions. The final timeline is 58.083 seconds after editorial trims and two short scene-change dissolves. Persian subtitles and feature labels plus an original instrumental score were added in post, with speech-sensitive ducking. Only the closing praise triggers pink cheeks.

The accepted source clips were generated in Flow using Omni 1.2 Flash Ingredients, 360p, 9:16, one output at a time; the final delivery is a local 720×1280 upscale of those accepted sources, with native-resolution subtitles and an exact copied AAC stream from accepted R03. It is not a new native 720p generation. No additional generation credits for the final upscale.

## Project artifacts

- [Director decisions](director-decisions.md), [character spec](character-rosa.md), [voice direction](voice-direction.md)
- [Staged manifest](manifest.json), [reference asset plan](asset-plan.md), [written storyboard](storyboard.md)
- [Six video prompts](video-prompts.md), [final dialogue and captions](captions.md)
- [R01 batch review](batch-review-R01.md), [R02 audio and editing review](batch-review-R02.md), [R03 approved alternate dialogue and final export](batch-review-R03.md)
- [Production report](production-report.md), [production event log](production-log.jsonl)
- [Flow feature map and custom OVD Shot Inspector](flow-feature-map.md)
- [Original music composition script](rosa_score.py), [R03 assembly script](build_preview_r03.py), [final 720p script](build_final_720p.py)
- [Behind-the-scenes workflow and local code](behind-the-scenes.md), [motion graphics script](build_rosa_bts.py) (BTS video delivered privately).

The project records partial and unsuccessful tests (including the unreliable attempts to shrink the mascot and correct pronunciation directly in Flow) instead of conflating generation with approval. R03 was approved after replacing the two troublesome lines with director-approved alternatives and using isolated voice recordings. The fictional protagonist is not a real-person likeness, and market and server interfaces contain no private account details or actual trades.

From repository root: `python scripts/next_stage.py examples/a-day-with-rosa/manifest.json`.

The sample is an AI-generated fictional illustrative film. Source reference attribution and licensing notes are in [wardrobe research](wardrobe-research.md); the project code license does not itself confer rights in third-party references. The soundtrack is original, sample-free music composed for this project.
