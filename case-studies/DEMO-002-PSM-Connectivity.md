# DEMO-002 | PSM session connectivity failure

> SIMULATED CASE STUDY — fictional scenario, evidence and expected results. No actual session recording or production incident is included.

## Incident summary
Authorized users in a test environment can initiate sessions, but connections to target group B end before the expected target session. A control target group works.

| Evidence | Simulated observation |
| --- | --- |
| E1 — Session request | Approved identity and account access stage succeeds |
| E2 — Scope comparison | Same broker supports sessions to unaffected test target group |
| E3 — Target-owner check | An approved change temporarily interrupted the target's remote-session service |
| E4 — Change record | Symptoms align with that affected test group's maintenance window |

## Hypothesis analysis
- Access policy denial: inconsistent with E1.
- Entire PSM unavailable: inconsistent with E2.
- Target-side service dependency: supported by E3 and E4.

## Simulated RCA
A target-side service dependency was interrupted during maintenance; the readiness checklist did not validate the PAM session path following the change.

## Corrective action (illustrative)
Request the target owner to restore the verified service through the approved change. Do not open an unauthorized direct-access path or weaken session controls.

## Expected validation
The intended approved session opens and exits normally, session metadata is reviewable as configured, and an unrelated unapproved identity remains denied.

## Prevention
Add representative brokered session acceptance tests and identify target-side service dependencies in maintenance planning.
