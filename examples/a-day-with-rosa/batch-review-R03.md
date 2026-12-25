# R03 — separate ADR of approved alternate sentences

Director confirmed R02 did not correct either pronunciation. Selected alternate script with no image changes:
- C02 Rosa: «حتماً، داده‌ها و ریسک‌ها رو بررسی می‌کنم.»
- C03 man: «به گیت‌هاب و فضای ابری گوگل وصلی؟»
The feature title still names Google Drive. Other dialogue, edited pacing and original score preserved.

## Fresh recording approach
Instead of repeating failed native edit, generated two separate studio-like speech recordings with one correct native Character and saved voice each (Rosa Playful / protagonist Natural Mid-Low). Omni 1.2 Flash Ingredients, 9:16, 360p, 6 seconds, x1, displayed 6 credits each (12 total; actual debit unverified). Both originals verified 360×640 H264 24fps 6.000s AAC 48k stereo 6.037s. Sampled frames show one speaking character, no other visual subjects. These visual recording images are not included in the edit. Exact speech content and native voice quality not independently listened/transcribed.

- C02 speech-like signal approximately 0.65–4.12s; extracted 0.58–4.20s and fitted to 3.47s at 1.043x tempo, RMS match -0.2 dB; placed 5.23–8.70s in source clip. Old dialogue region 5.06–8.86s replaced with tapered edges and quiet sampled room tone.
- C03 speech-like signal approximately 0.83–3.43s; extracted 0.75–3.51s and fitted to 2.67s at 1.034x tempo, RMS match +1.0 dB; placed 2.27–4.94s in source. Old male dialogue region 2.18–5.05s replaced with tapered edges and quiet sampled room tone.
- R02 score gain envelope, stage and master volume, shot ordering, source visuals and timeline retained; only two subtitles changed. Pre-encode PCM samples compared R02 versus R03: identical outside 14.477–18.276s and 21.056–23.925s (319,605 of 2,788,000 samples differ). Aggregate scene audio may be re-encoded in MP4; exact PCM measurement is for mix before encode. No exact phoneme-level sync claimed; the spoken wording intentionally changed and picture was not regenerated.
- R03 output 58.083333s 360×640 H264 24fps / AAC stereo 48 kHz; 4,643,788 bytes. Full decode successful. Final mix mean -19.7 dBFS, peak -1.0 dBFS. Revised Persian subtitles inspected. Final private combined preview delivered. Need director listening and lip-sync approval, no additional autonomous paid rerender.

Reproduction: `build_preview_r03.py` requires R02 source files, native edit audio candidates used only to reconstruct prior music/level envelope, original score stem, and private standalone ADR source files. The script does not invoke provider services.

## R03 director acceptance and final 720p upscale (2026-12-26 Tehran)
Director reviewed and approved R03 after the two alternate utterances. Accepted the complete six-shot 58.083s timeline. The delivered final 720×1280 H264 24fps video is a local Lanczos upscale of approved 360p source visuals with a very light sharpen and subtitles rendered at delivery resolution; no new native render or additional generation credits. Approved R03 AAC stream copied without re-encoding; SHA-256 445a44ae8214358a8ead560abc07063e80a87d6313ac90dfb8ab264c6017adad exactly matches. 58.083333s/13,756,472 bytes; full decode and visual caption sample checked. Private final delivered. This is not a new native-resolution 720p synthesis; source detail cannot be recovered by scaling alone. Public video example publication requires separate explicit approval; until then only documentation and scripts are public.

## Public example (director-authorized)
On 2026-12-26 Tehran time the director explicitly approved public sharing of the accepted R03 360p MP4 in this repository. [Public sample](media/a-day-with-rosa.mp4) is the accepted 58.083-second version, 4,643,788 bytes, SHA-256 9f947e02e46833f5e39b8c216d97da44b083c9a3d5d7e2f15d068fc51fb96573. The 720p delivery, raw recordings and sources remain private.
