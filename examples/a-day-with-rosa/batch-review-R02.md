# R02 — targeted pronunciation, continuity and original score

Director listened to R01 and found these issues: Rosa said چِشم rather than چَشم, the man mispronounced Drive, and dialogue continuity should feel livelier and smoother. Other aspects described as good. Director requested background music and local editing where possible, Flow edits only where needed.

## Actual correction process
- One 360p native edit each in C02/C03 targeted correct pronunciation (چَشم /tʃæʃm/ and Drive /draɪv/ + Persian -am), requested voices and visible timing unchanged; numeric edit quote not exposed and actual debit unverified.
- Both edited outputs were H264 360×640 24fps 10.000 seconds, AAC 48 kHz stereo 10.026667 seconds. Visual samples broadly retained source; waveforms correlated to originals at +0.04267s delay. Global normalized correlation approx 0.888 (C02), 0.958 (C03), showing similarities but not proving phonetic correction.
- For C02 only female reply 5.06–8.85s and C03 only male question 2.21–4.92s patched from aligned native candidate with 90ms tapered edges. Original video images and remaining source audio retained, except modest mix levels. Exact pronunciation and phoneme synchronization still require director listening; do not claim verified correction.
- Trimmed small non-dialogue head/tail pauses. Short 5/6-frame dissolves at home→cafe and cafe→waterfront; hard cuts inside locations with softened audio edges; around 58.08 seconds. Captions retimed for the trims and overlaps.
- Original sample-free instrumental cue composed for this film (felt-like keys, soft pads, bass and subtle bell accents; no third-party musical recording or melody). Score stem, not AI music within Flow clips. Music RMS -31.4 dBFS vs dialogue/ambience -18.7 dBFS prior to final headroom trim. Automatic speech-sensitive music gain attack/release. Final AAC mix mean -19.8 dBFS, peak -1.0 dBFS. No semantic independent audio listening; director should judge music, timing, intelligibility and words.

## Export and review
- H264 360×640/24 fps 58.083333s; AAC stereo 48kHz 58.083s; MP4 4,642,254 bytes, full decode successful. All six visual scenes present; opening/title, captions, transitions and praise-only blush reviewed visually. R02 delivered privately for joint review. No paid high-resolution production or public upload.
- Reproducible sample-free score and edit scripts in this project folder: `rosa_score.py` and `build_preview_r02.py`. Inputs are privately retained generated video files; they are not published with these scripts. The prior R01 script produces the source ASS style used by R02. Run from a workspace containing the exact source files named in the scripts.

## R02 listening result (2026-12-26 Tehran)
Director confirmed both target words still pronounced incorrectly after the native edit/audio patch. Treat correction workflow as failed for phonetics even though technical delivery succeeded. No automatic repeat. Director to choose between equivalent, easier-to-pronounce alternative lines (separate title still names Drive) and keeping exact wording with separately verified dubbing.
