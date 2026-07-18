# Project state

Updated: 2026-07-18

- Status: active independent project; maintain the current editorial comparison-site scope.
- Product: static product-research landing site with methodology, comparison, journal, product, founder, and coming-soon store pages.
- Stack: standalone HTML/CSS/JavaScript on GitHub Pages; no package manager or build step.
- Baseline: nine HTML routes; local links resolve; responsive metadata is present; external Google Fonts and Amazon search links are used.
- Current task: run the zero-dependency static regression gate automatically in GitHub Actions for content and gate changes.
- Validation: static/Python checks pass locally; CI is read-only, dependency-free, and does not deploy. The parent PR's real 390px browser smoke confirms no document overflow, 44px Amazon targets, and a labelled keyboard-focusable comparison scroller.
- Evidence blocker: the repository contains precise scores and claims about testing, review synthesis, rejection rates, and published raw results, but no cited source ledger or raw methodology appendix was found. Do not strengthen or redistribute these claims until evidence is supplied.
- Release: branch and Draft PR only; no automatic GitHub Pages production deployment.
- Next: merge the integrity-gate PR, then this CI PR; create a source ledger and truthfully label unsupported scores/claims after the owner supplies evidence or approves a scoped copy correction.
