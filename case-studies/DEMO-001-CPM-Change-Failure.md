# DEMO-001 | CPM change failure

> SIMULATED CASE STUDY — invented practice evidence and outcome, not a real incident or an observed lab result.

## Incident summary
In the fictional lab, scheduled password-change operations for five test accounts on target group A failed. A separate test group on the same CPM remained healthy. No password values are shown.

| Evidence | Simulated observation |
| --- | --- |
| E1 — Operation history | Failures begin after an approved test target policy change |
| E2 — Component health | The CPM remains healthy; unaffected group still processes |
| E3 — Target-owner review | Changed target password requirements no longer match the approved test platform assumptions |
| E4 — Authorization review | Account ownership and management scope are unchanged |

## Hypothesis analysis
- CPM outage: less likely given E2.
- Individual account lockout: insufficient to explain the group-level pattern.
- Target policy mismatch: supported by E1–E3, subject to owner-approved reproduction.

## Simulated RCA
The target policy change and the existing test platform assumptions were incompatible. The change review did not include the PAM credential-management compatibility check.

## Corrective action (illustrative)
Coordinate with target and PAM owners to approve a supported alignment of the policy and platform, then test on a designated non-production account. Avoid speculative reconciliation or repeated retries.

## Expected validation
A single authorized test change and following verification pass; unaffected group remains healthy; monitoring shows no new errors. Only then consider controlled staged recovery of the remaining test group.

## Prevention
Add PAM dependency testing to target policy changes, document ownership and verify a representative test account before wider rollout.
