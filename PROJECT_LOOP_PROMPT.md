# Project loop

1. Read `AGENTS.md`, this file, and `.ai/PROJECT_STATE.md`; inspect Git status and recent history.
2. Choose one bounded task in this order: truth/evidence risk, broken flow, failed check, accessibility/mobile, performance, then approved feature work.
3. State the target files, acceptance criteria, and verification before editing.
4. Preserve unrelated work and avoid changing product claims without source evidence.
5. Run `python3 scripts/check_static.py`; add a 390px keyboard/browser smoke when UI changes.
6. Review the complete diff and update `.ai/PROJECT_STATE.md` without exceeding 40 lines.
7. Commit coherently on a non-protected branch. Push or preview only after secret review; never promote production automatically.
