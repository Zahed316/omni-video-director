---
name: ovd-production-log
description: Track video project choices, versions, approved assets, actual runs, costs and blockers in an append-only event log and human-readable Markdown status; independently review progress or reconstruct current state without generating media.
---

# Production Log

Own event history and reports only, not creative choices or generation. Use a project's existing manifest and approved artifacts; do not infer missing events or claim attempted work succeeded. Separate what the user approved from proposed, generated, reviewed, and published. Preserve UTC time and, if useful, local time in human reports. Use versioned IDs for assets and clips. Avoid raw credentials, session IDs, private source images, account information or secret URLs in public repos.

## Record
Keep `production-log.jsonl` as append-only one JSON object per event. Use stable event_id, occurred_at (UTC ISO string; null if unknown), module, scope, event_type, status, summary, artifact paths/version, source/evidence, decisions and dependencies. For costs use a separate object: provider, unit (credits, image quota, actual currency), displayed quote, actual charged (null if unverified), number of outputs, result. A free credit quote does not prove unlimited image quota; don't fabricate usage balance. Record code/test results only if actually performed. A superseding event references the earlier ID rather than rewriting the old entry.

`manifest.json` is the current working snapshot. Update only fields the owning module has authorized and note downstream dependencies. `production-report.md` is a short human view: goals; approved choices; completed and pending stages; selected asset versions; cost evidence; blockers; next action; links to approved deliverables. Reports may omit private data. If a change is unapproved, record as proposal; if user declines, keep the old approved state and log the decline. The log does not authorize actions or replace user confirmation.

## Reconstruct/review
Read events in order, identify latest accepted values by scope/path, show superseded vs current decisions, and compare with manifest. Flag inconsistencies and ask before resolving ambiguous ownership. Do not silently normalize Persian utterances. Use only authoritative observed provider billing and verified tool results. Provide short status for user or a detailed Markdown report when requested; preserve raw logs for audit, avoid overwhelming the user with every event.

## Module event contract
See `docs/module-contract.md` if available. A minimal event shape:
```json
{"event_id":"e-001","occurred_at":"2026-01-01T00:00:00Z","module":"character","scope":"character:demo","event_type":"decision","status":"chosen","summary":"Approve eye shape","changes":[{"path":"face.eyes.shape","old":"round","new":"oval"}],"artifacts":[],"dependencies":["shot:review"],"evidence":"user explicitly confirmed"}
```

This example is illustrative, not an actual event. A report can be the sole requested output; don't alter project state or generate media when asked only "where are we?".
