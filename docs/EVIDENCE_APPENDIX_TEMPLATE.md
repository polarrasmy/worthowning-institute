# WorthOwning evidence appendix template

Status: blank collection template — not a published test result.

Copy this file for one dated cohort. Do not replace brackets with estimates. If a field was not measured, write `not measured` and explain why under Limitations.

## Release identity

- Appendix ID: `[category-year-sequence]`
- Protocol version: `[locked version or commit]`
- Protocol locked at: `[ISO 8601 date and time]`
- Test window: `[start]` to `[end]`
- Recorder: `[name or accountable role]`
- Independent verifier: `[name or not yet assigned]`
- Publication status: `draft`

## Cohort and acquisition provenance

Use one row per physical unit. A product name alone is not enough to reproduce a test.

| Candidate ID | Product and variant | Capacity / size | Colour | Serial / lot | Seller | Order date | Price, currency, tax | Funding source | Condition on arrival |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `[unit-01]` | `[record]` | `[record]` | `[record]` | `[record or unavailable]` | `[record]` | `[date]` | `[record]` | `[self-funded / supplied — disclose]` | `[record]` |

## Commercial and editorial disclosure

- Manufacturer contact before testing: `[none / describe]`
- Product supplied, discounted, or reimbursed: `[no / describe]`
- Affiliate or retailer relationship: `[none / describe]`
- Sponsor or editorial restriction: `[none / describe]`
- Conflicts relevant to the verdict: `[none known / describe]`

## Environment and instruments

| Item | Model / identifier | Calibration or verification | Unit | Evidence file |
| --- | --- | --- | --- | --- |
| Ambient thermometer | `[record]` | `[date and method]` | `°C` | `[repository path]` |
| Liquid thermometer | `[record]` | `[date and method]` | `°C` | `[repository path]` |
| Scale | `[record]` | `[date and method]` | `g` | `[repository path]` |
| Timer | `[record]` | `[verification method]` | `s` | `[repository path]` |

- Test location: `[record]`
- Ambient conditions: `[temperature, humidity, relevant surface]`
- Water source and starting procedure: `[record]`

## Locked procedures

Record the exact procedure before entering outcomes.

### Thermal retention

- Fill volume and starting temperature: `[record]`
- Lid state and opening schedule: `[record]`
- Reading intervals: `[record]`
- Repetitions per unit: `[record]`
- Pass/fail or scoring rule: `[record before testing]`

### Leak and reseal

- Fill volume: `[record]`
- Orientation and duration: `[record]`
- Absorbent-paper or mass-loss method: `[record]`
- Reseal check after impact: `[record]`

### Drop and durability

- Drop height, surface, and orientation sequence: `[record]`
- Number of repetitions: `[record]`
- Pre/post inspection method: `[record]`
- Stop condition: `[record]`

### Usability and cleaning

- Tasks and evaluator instructions: `[record]`
- Timing or rating scale: `[record]`
- Cleaning method and inspection: `[record]`

## Raw measurements

Keep original precision here. Rounding belongs in the published calculation, not the source table.

| Candidate ID | Run | Metric | Timestamp / interval | Raw value | Unit | Observation | Evidence file |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `[unit-01]` | `[1]` | `[thermal / leak / drop / usability / cleaning / mass]` | `[record]` | `[record]` | `[record]` | `[record without interpretation]` | `[repository path]` |

## Deviations and excluded readings

| Candidate ID | Procedure step | Deviation or exclusion | Decision | Decision owner | Evidence file |
| --- | --- | --- | --- | --- | --- |
| `[unit-01]` | `[record]` | `[record]` | `[repeat / retain / exclude]` | `[record]` | `[repository path]` |

## Score calculation

No score may appear unless every input links back to a raw row above and follows the locked Worth Score model.

| Candidate ID | Pillar | Raw-row references | Normalisation rule | Pillar score | Weight | Weighted value |
| --- | --- | --- | --- | --- | --- | --- |
| `[unit-01]` | `[Performance]` | `[row IDs]` | `[locked rule]` | `[calculated]` | `[locked weight]` | `[calculated]` |

- Final-score formula/version: `[reference]`
- Rounding rule: `[reference]`
- Hard gates or caps applied: `[none / identify rule and evidence]`
- Calculation artifact: `[repository path]`

## Limitations

- Missing measurements: `[record]`
- Sample-size limits: `[record]`
- Instrument or environment limits: `[record]`
- Generalisations this test cannot support: `[record]`
- Retest conditions: `[record]`

## Media and source ledger

| Evidence ID | File / URL | Captured or accessed | Owner / publisher | Permission or licence | Supports |
| --- | --- | --- | --- | --- | --- |
| `[evidence-001]` | `[repository path or authoritative URL]` | `[date]` | `[record]` | `[record]` | `[candidate, procedure, or claim]` |

## Verification and publication gate

- [ ] Protocol was locked before outcomes were entered.
- [ ] Every physical unit has acquisition provenance.
- [ ] Instrument checks and environment are recorded.
- [ ] Raw measurements retain their original precision.
- [ ] Exclusions and deviations are visible.
- [ ] Every score input points to raw rows and a locked rule.
- [ ] Limitations appear beside the verdict, not only in this appendix.
- [ ] Commercial relationships and permissions are disclosed.
- [ ] A second person reproduced the calculation.
- [ ] Public copy, tables, footage, and this appendix agree.

Verifier: `[name]`
Verified at: `[ISO 8601 date and time]`
Publication decision: `blocked until every required item above is complete`
