# Interactive exploration contract

Use an adaptive tree, not a mandatory checklist. A branch is a domain, an item is a creative decision, and a leaf is a selectable property. The user can set, skip, revisit or combine branches in any order. If three alternatives do not fit, offer fewer meaningful alternatives with room for their own input. For navigation, show a concise menu of candidate sub-branches instead of treating them as answer alternatives.

## Session state
Record component ID, current path, scope (project / subject / scene / clip / prop), evidence/source, existing choice, alternatives, selected value, status (unresolved / proposed / chosen / delegated / not_applicable), and dependencies. Keep a versioned design spec; don't treat assistant recommendations as choices. Read the manifest only when project-specific. Protect private assets and user intent.

## Independent operation and integration
- Review mode: audit only selected component against existing spec/reference. Report observed discrepancies and potential improvements, no unrequested changes.
- Explore mode: expand selected branch and teach what choices affect story/perception, offer concrete alternatives and permit custom.
- Revision mode: accept precise user-selected delta, identify locked fields and dependencies; produce revised text or, if explicitly authorized, a targeted image edit.
- Output mode: produce a reality-checked standalone character/scene/shot/story brief or scoped prompt; downstream skills can load it without re-interviewing agreed details.
- Return to OVD Deep Director when full criterion-by-criterion confirmation is requested; to Flow Production only when rendering or actual asset work is authorized.

## Example delta record
```json
{"scope":"Rosa","path":"character.face.cheeks.trigger","old":"proposed: blush on happy or shy emotion","new":"blush only when protagonist praises Rosa","status":"chosen","locked":["sphere size","eyes","violet halo","neutral cheeks elsewhere"],"review_dependencies":["neutral reference","praise expression reference","ending shot prompt","continuity audit"]}
```
An approval applies to the actual version, not all subsequent changes. Exact dialogue is retained as Unicode; quote/normalization corrections require explicit user input. Do not produce a new clip just because a branch was reviewed.
