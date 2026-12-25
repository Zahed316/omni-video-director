# Flow feature map and OVD integration

Observed in the project's web UI 2026-12-25. Availability, model versions and credits can change; recheck before running. Only use tools that solve a production need.

| Feature | Use in this project | Status |
|---|---|---|
| Characters | Reusable character description, neutral front and 3/4 reference images, named voice. Keep praise blush separate; first make and review both neutral views. | Native test Character created from v4/v6, description and Despina custom voice attached, then selectable in Ingredients; no final approval. |
| Character X-Ray | Targeted optional critique and prompt refinement; compare suggestions with director-approved traits. | Template opened; private copy visible in My Tools; not run. Older model banner and potential credit warning observed. |
| Shot Explorer | Explore preset alternative camera angles from approved reference, save useful results to gallery. | Verified scoped test: Pro > Perspective > side on v4; stronger oblique v6, identity retained, saved and downloaded. Exact angle and other presets untested. |
| Scene Explorer | Establish consistent locations and related environment views. | Listed; not tested. |
| Storyboard Studio / Story Sketch | Visualize written boards after identity and scene references approved. Do not let auto-generated suggestions replace exact approved dialogue or story. | Listed; not tested. |
| Grid Architect | Extract individual frames from a review storyboard grid. | Listed; not tested. |
| Prompt Tree / Style Writer | Branch selective edits, or turn visual reference into style prompt. OVD's repo remains decision source. | Listed; not tested. |
| 3D Model Visualizer | Guide image generation using an actual 3D model if one is available. Does not itself establish that Flow produces an editable mesh. | Experimental template listed; not tested. |
| Image Extract / Mask Magic / Image Editor | Isolate elements or repair selected regions without redoing the whole image. | Standalone tools listed; native editor segment Extract NB3 verified for phone/laptop (separate transparent PNGs reused as cafe ingredients). Mask Magic and standalone Image Extract not executed. |
| Stringout Creator / Scenebuilder | Arrange and trim accepted video clips. Prefer existing scene editor unless another tool solves a concrete issue. | Template listed; no clips yet. |
| Type Overlays | Potential titles; test Persian RTL rendering before using. Captions added in post. | Listed; not tested. |
| Flow Agent | Project-scoped instructions, brainstorming, safe asset preparation; leave generation confirmation on; never authorize broad paid batch operations. | Available per docs and project UI. |
| OVD Shot Inspector | Private text-only mini-app for reviewing and exporting all 11 criteria, exact Persian dialogue, mechanical readiness and manual cost estimates. | Created and verified reopened; tested sample, local arithmetic, exact lines, JSON preview and persistence. No media generation. |

## OVD Shot Inspector v1 builder requirements
Persian RTL and optional English labels; all 11 shot criteria with states; shot duration, mode, aspect ratio, manual credit quote × output count; character identity + start/end states; exact Persian speaker lines; mechanical missing-essential summary; copyable editable English section labels and JSON export; sample; confirm reset. No automated media, external network requests, uploads or sharing in the requested design. The tool is supplementary, not a model-quality or approval certificate. No public private project link is retained here.

Observed sample check: 9 confirmed, 2 optional, no missing essentials, manual quote 24 × 2 = 48, both exact Persian lines reproduced including half-spaces, JSON preview displayed the same values; app/sample reopened after Done. Clipboard/download, code-level network guarantees and failure-mode tests remain unverified.

## Official documentation
- Characters and collections: https://support.google.com/flow/answer/16935308
- Tools: https://support.google.com/flow/answer/17104535
- Agent: https://support.google.com/flow/answer/17093911
- Video editing and Scenebuilder: https://support.google.com/flow/answer/16935718

Tools create queries have separate quota; UI stated creation currently costs no credits. Generating media through Tools or Agent may spend credits: inspect each actual operation and obtain approval first.

### Reproducible Shot Explorer test
Open template, select an approved neutral reference, choose Pro, inspect model mapping and credit warning, then run one approved Perspective > side test. Compare to the original before saving; both eyes and shape should remain plausible under turn; no automatic use as master. The UI offers presets overhead/side/back, pan and zoom, not an exact-degree slider. This run returned a landscape 1344×756 still. It demonstrated alternate-view exploration but not 3D geometry or arbitrary angles. See Google image pricing: https://support.google.com/flow/answer/16729550.

See [reusable Flow Tools skill](../../flow-tools/SKILL.md) and its catalog for offline routing. Lowest-quality prototype policy: 360p where supported, x1, shortest adequate duration, increase only after director approval; first 6s 720p test was initiated before this new instruction.

### Save frame → guided still
Validated native frame reuse: open the approved video edit page; click timeline around 1.7s (display 00:01:16), hover video preview, click Save frame, wait for Frame saved toast and new saved image in project library. Select image composer, then add saved image through picker (auto-attached in this run); use second master v4 as identity and saved frame as angle/geometry. Nano Banana 3, 1K, square, x1, displayed 0 credits; original v7 1024×1024 JPEG inspected. Candidate preserves recognizable white lobed form, plum eyes, faint brows, near-invisible mouth, neutral cheeks, subtle violet halo and smoother contour; both eyes visible and no obvious extra rear bulb in this oblique view. Exact angle and unseen rear geometry not guaranteed; director review pending.

### Native image history Edit / Save to projects
v8 visual candidate generated from v4 with Nano Banana 3 Edit, original 1:1, 1K, one output, displayed 0 credits. Original 1024×1024 JPEG: recognizable stable white glossy lobed body, plum eyes, halo and framing; separate localized warm pink cheek color, softened brow expression and tiny closed-mouth smile. No additional accessories. Static expression is visually present, not proof of correct timing or praise-trigger in animation. The native edit created a new version within v4; selecting original history tile restored neutral preview and project card. Hover desired edited history tile > Save to projects produced independent image; saved copy inherited v4 name, so rename to v8 Praise Blush. An initial click completed asynchronously and a second created another copy; both verified in project. Duplicate labeled as such, no deletion. Next time wait for toast and inspect library before retry. Use only neutral v4 and v7 for identity, separate v8 expression reference only on compliment; director approval pending.

### Replacing a character view and separate language voice
Director accepted v9 praise still; use v4 / v7 as neutral references and v9 only after praise. Native test Character updated: retained v4 Portrait, removed old v6 Body association only (explicit dialog; source v6 remained in project picker), Add from project v7; visible new Body, both variants. Character info updated to smooth rear and English-first/Persian post-dub. Custom Rosa English — Despina saved with distinct English sample and performance, prior Persian Despina custom remains; English named voice selected and attached. The actual character ingredient picker showed both variants and new English voice. One 360p/6s/9:16 Ingredients x1 pilot submitted at displayed quote 6 credits, fixed frontal pose, one English line; user listening required. No final production clip accepted.
