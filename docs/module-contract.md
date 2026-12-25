# Module ownership and exchange contract

A clean layered toolkit: reusable studio core → independently callable modules → each module's own reference tree and choices. External media tools are a separate execution layer.

## Ownership
- Core: routing, version awareness and handoff shape; no creative decisions.
- Story: premise, hook, narrative beats, dialogue, emotional arc.
- Character: identity, immutable character traits, conditional expression, references; refer to the Voice Lab record for voice signature.
- Voice: speaker signature, per-line performance, spoken language/locale, pronunciation, voice & lip-sync review and dubbing strategy; story owns exact dialogue and production owns rendering.
- Design: action, blocking, scene, camera, lens, light, color, timing, audio placement, cut and exclusion decisions per project/scene/clip.
- OVD: combines approved creative records into a prompt package; deeper full-criterion review optional.
- Production orchestration: stage gate, provider capability verification, asset/clip execution and acceptance.
- Logging: history and report; never changes owner decisions or initiates a render.

If a property spans domains (e.g. voice signature vs scene sound timing), record one canonical owner and the dependent module's reference. Shared vocabulary/API contracts are not shared write access. In standalone mode a module accepts a scope and has its own instructions/references, so missing another module cannot force re-interview or generation. A module only returns edits within its scope unless the user approves an explicit cross-module proposal.

## Handoff envelope
```json
{"contract_version":1,"module":"character","scope":"character:Rosa","revision":2,
 "changes":[{"path":"expression.blush.trigger","old":"happy or shy","new":"only after protagonist praises Rosa","status":"chosen"}],
 "locked":["silhouette","color","face"],"assets":[{"id":"Rosa-neutral","version":"v2","status":"generated"}],
 "dependencies":[{"module":"story","scope":"closing dialogue","reason":"trigger must be present","action":"review"},{"module":"design","scope":"C06","reason":"visible reaction state","action":"review"}],
 "provenance":"user-approved design decision; actual media acceptance recorded separately"}
```
The envelope illustrates structure, not an assertion of a particular project's approval. Accept user-selected deltas; preserve all other fields. Distinguish proposed/approved values, refer to exact context and version, use stable IDs and never invent provider attachment IDs. Downstream dependencies are invalidation/review signals, not authorization to overwrite or regenerate. No cycles of automatic writes; changes flow from the owner to a reviewed handoff and explicit dependent decisions.

## Storage
Each project uses its own folder containing approved module-specific docs, manifest snapshot, optional decision records keyed by owner/scope, immutable event log, and current report. Reference catalogs reside inside their module. Store public, approved example media only; keep private material and keys elsewhere. Use original language exact Unicode for dialogue, record corrections explicitly. Future modules (lighting, soundscape, visual review, motion) may adopt this same contract without changing other modules.

## Tests
Check that standalone targeted modifications preserve unrelated data; a candidate review doesn't approve a decision; a rejected/failed downstream artifact can't mark its stage complete; revisiting a property produces a scoped delta and flags direct dependencies; finish doesn't force other modules to complete. Existing local manifest validator checks mechanical stage order, totals and reference IDs only, not this full semantic contract.

- Flow Tools owns the provider capability catalog and scoped recipes/evidence, not project media or creative approvals. It proposes tool selection and prerequisites to Flow Production. Low-resolution prototype and final production profiles are distinct.
