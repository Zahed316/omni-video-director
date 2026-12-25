# Evidence-gated OVD improvements

Keep `docs/knowledge-registry.json` as the reusable package's scoped evidence index. A candidate may be useful without being ready for the production path.

1. **Discovered**: plausible idea or source. Record origin, purpose, assumptions; do not make it the default.
2. **Observed**: visible tool or documented capability, account/model/UI checked. Not a successful execution.
3. **Tested**: run a narrow, repeatable case with expected and actual output; record pass/fail/partial and limitations. No general claims from one sample.
4. **Verified**: a passing evidence record supports a defined eligible scope. The maintainer can accept the technical result in this exact scope; creative decisions, media credits, uploads/right confirmations and publication still require independent authorization.
5. **Retired**: obsolete/failed/superseded; retain historical evidence but remove from eligible scope.

Use actual current official docs for model and pricing changes. Prefer text-only and synthetic tests; do not spend credits merely to catalogue a feature. For any requested media test, state device/model/version/settings, source/reference permission, quote, expected visual/audio traits, actual result and reviewer; distinguish generated, inspected, and director-approved. Failure or partial results stay visible; do not repeat expensive attempts without authorization. Recheck capabilities when version/account/UI changes.

Record tool registry updates alongside relevant skill and reproducible test instructions, and run offline checks:
```sh
python scripts/check_knowledge.py
python -m unittest discover -s tests -v
```
Only promote a finding after success **within its actual tested scope**. A listing is not a verified tool. The current service's availability and user approval must be checked anew before any external action. Leave sources private if they contain user data; public registry holds summaries, anonymized evidence and public docs, never account identifiers or source screenshots.

Use existing workflows when they already solve the task. Avoid new skill/tool duplication without a clear efficiency or quality gain.
