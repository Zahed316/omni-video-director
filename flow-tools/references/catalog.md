# Google Flow capability catalog — 2026-12-25

Use this offline for planning and prerequisite selection. It records controls seen in the user's web project and official documentation, not a promise of availability on every account. For execution, check only the relevant live setting, price, entitlement and warnings. Registry tracks scoped tests.

## Core native features
| Feature | Use | Prerequisite / decision note | Evidence |
|---|---|---|---|
| Characters | Reuse identity, up to 2 image views, optional voice and personality/description | Existing image(s) or generate portrait; name; choose Portrait and Body slots; optional voice reference | One native test character created, both images and custom voice attached; actual generation fidelity separately tested |
| Voices | Built-in and customizable voice references | Select a base voice; sample dialogue (observed max 120 characters), performance text; preview and save custom, select saved item; verify actual label | Despina custom saved and attached, Persian text preserved in UI; audio pronunciation not guaranteed |
| Collections/library | Project-scoped grouping of assets and search | Name/organize assets or create collections; don't delete prior approved versions | Official/observed |
| Flow Agent | Brainstorm, refine prompts, organize/project instructions | Optional project instructions; keep confirmation for media ON; text query quota separate | UI observed/docs; not tested end-to-end |
| Images | Nano Banana scene/ref/repair | Image 1K x1 as standard start; square character reference or scene ratio; Nano Banana 3 available in checked UI; 0 image credits with separate model quota | Standard generations and reference insertion tested |
| Video | Omni 1.2 Flash, Ingredients or Frames | 9:16 or 16:9; observed 360p and 720p, x1; length 10s and selectable max 15s on checked account; each actual mode/quote recheck. Voice refs only Ingredients per docs | Profile checked; one 6s 720p character test rendered and assessed as partial (motion hold failed; audio track non-silent, exact speech unverified) |
| Scenebuilder | Arrange, trim, preview and download clips | Requires accepted clips; captions/titles may need separate editing or subtitle tool | Documented, not rendered here |
| History & saved frames | Retain versions, extract reusable frame from approved output | Actual inspected output; frame and image roles separate | Image history/download, Edit / Save to projects independent variant and native Save frame from T02 tested; saved frame appeared as selectable image, reused alongside master v4; output history confirmed both ingredients. Exact angle/shape still requires review. |

## Image tools
| Tool | Purpose and prerequisite | Status |
|---|---|---|
| Shot Explorer (Google template) | Approved input still; select Fast/Pro; presets Perspective overhead/side/back, Pan left/right/up/down, Zoom in/out/extreme detail, surprise; Save to gallery; exact degree slider not seen | Verified Pro side preset, independent alternate still and gallery download; 1344×756 returned |
| Scene Explorer | Starting location image; related scene views; use for consistency not independent location rebuild | Observed |
| Native Image Editor: detected object Extract NB3 | Existing still with detected object overlay; select object > Extract > Extract NB3 > Done, wait toast and separate result; rename and inspect alpha, then attach as ingredient | Verified on two home devices, separate 756×1344 RGBA PNGs, both attached to cafe and visible in history; no numeric extraction quote shown; exact geometry and video continuity not guaranteed |
| Mask Magic | Input + selected region segmentation for localized repair | Observed |
| Image Extract (Nano Banana 3) | Input image; separate into up to 6 transparent layers; Google AI Plus/Pro/Ultra; dedicated quota | Observed/docs; not executed |
| SVG Editor (Nano Banana 3) | Input image; editable vector layers/export SVG; specialized quota | Observed/docs; not executed |
| Simple Sketch / Converge | Sketch as blocking input; visual interpretation | Observed |
| Mockup | Existing image composited in candidate environment | Observed |
| Grid Architect | Grid/contact sheet input; extract individual images; never use full board as one video frame | Observed; native 2×2 generation from three dedicated references tested with partial semantic fidelity, native panel detection seen, individual extraction not tested |
| Parallax Poster | Input flat poster; 2.5D look; not an actual 3D model | Observed |
| Blueprint Editor | Floorplan for spatial edits; only if layout matters | Observed |
| Image Brush / Collage / Sticker Maker / Form Fill | Separate objects or compose graphic assets; use only for applicable project | Observed |

## Script and prompting tools
| Tool | Use and prerequisite | Status |
|---|---|---|
| OVD Shot Inspector | Private text-only 11-criteria form, identity/start/end states, manual credit quote × count, exact Persian dialogue, mechanical readiness, editable prompt, JSON preview/export | Verified synthetic sample and persistence; clipboard/download or source/network audit not verified |
| Character X-Ray | Character portrait or textual brief; Gemini candidate feedback, select suggestions, construct refinement prompt | Opened/private copy created; not run |
| Style Writer | Mood board/reference images → style prompt for visual continuity | Observed |
| Storyboard Studio | Script, cast and reference style before visual boards; preserve approved screenplay | Observed |
| Story Sketch | Visualize storyboard in selected look | Observed |
| Prompt Tree | Branching prompt revisions; do not lose locked choices | Observed |

## Video/post tools
| Tool | Use and prerequisite | Status |
|---|---|---|
| Stringout Creator | Multiple accepted clips; stitch sequence; compare Scenebuilder | Observed |
| Type Overlays | Video input + titles; verify Persian text direction and typography before adopting | Observed |
| Transition Machine | Two accepted shots; only where intentional transition needed; avoid changing timing or identity | Observed |
| Video Resizer | Video source + intended aspect; check crop/safe zone and original readability | Observed |
| Shader Effects, pixelBento, Weirdcore, Video Granulator | Style filters or effects, only if director specifically wants them | Observed |
| Video Sketch / Poster Designer | Draw over existing video or make animated poster | Observed |

## Experimental
3D Model Visualizer uses a supplied 3D model to guide generation; does not prove Flow produces editable meshes. Frame Deconstructor makes 3D-style sculpture from video/GIF; DepthWarp 4D gives a different dimensional view; Scout360 explores a 360° environment from an image. Other observed templates: Blob Tracking, Webcam Set, Datamosh, Ribbit, Whisk, Pose Text, 3D Face Swap. These are untested; no default use, no unauthorized identity edits or extra costs.

## Model/cost notes
- Pro in Shot Explorer currently showed a legacy Nano Banana Pro → Nano Banana 3 banner; Fast legacy Nano Banana 2 requests → 2.1. Do not infer this mapping for every applet.
- Official Flow docs state image generations/upscales currently cost zero credits, separate daily quotas; tool warning may still appear and some tools can initiate other media. Screenshot/banner is not an individual bill.
- Omni 720p currently displayed 30 credits for 10s and 18 for 6s. Official docs describe 360p at one-third of 720p cost; actual UI comparison verified 6s 720p = 18 credits vs 6s 360p = 6 credits. Default initial previews to 360p and a single output, shortest adequate duration, and recheck actual UI quote; increase quality only after approval. Keep final target resolution distinct.
- Tools creation on web/PC requires eligible Google AI plan; builder UI displayed no credits for creation; generation through a Tool may consume credits. Creation/query limits can differ from media credits. Do not run templates just because they are listed.
- Official docs: [models](https://support.google.com/flow/answer/16352836), [images](https://support.google.com/flow/answer/16729550), [video creation / Ingredients](https://support.google.com/flow/answer/16353334), [Characters/collections](https://support.google.com/flow/answer/16935308), [Tools](https://support.google.com/flow/answer/17104535), [Agent](https://support.google.com/flow/answer/17093911), [editing/Scenebuilder](https://support.google.com/flow/answer/16935718), [credits](https://support.google.com/flow/answer/16526234).
