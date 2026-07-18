# WorthOwning Institute maintenance guide

- Keep this a focused static editorial site; do not turn it into a marketplace or application without approval.
- Treat scores, test results, prices, rankings, commissions, and product claims as evidence-bound content. Do not invent or strengthen them.
- Preserve the existing visual identity and all unrelated copy while making small, reviewable changes.
- Keep every local page reachable, keyboard usable, mobile-safe at 390px, and free of horizontal overflow.
- Do not add affiliate identifiers, analytics, credentials, or external services unless the owner supplies and approves them.
- Run `python3 scripts/check_static.py` after every change.
- Work on a non-protected branch, review the diff, and open a Draft PR only after checks pass. Never deploy production automatically.
