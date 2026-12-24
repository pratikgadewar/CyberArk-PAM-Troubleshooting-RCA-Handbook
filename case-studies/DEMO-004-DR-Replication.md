# DEMO-004 | DR replication freshness alert

> SIMULATED CASE STUDY — fictional incident record, not measured resilience data. Do not interpret this as evidence of a successful DR exercise.

## Incident summary
A sandbox recovery monitor reports that the last successful replication check is older than the lab's approved monitoring threshold. Primary PAM service checks are healthy.

| Evidence | Simulated observation |
| --- | --- |
| E1 — Monitoring history | Replication-freshness indicator has changed from its healthy baseline |
| E2 — Primary workflow checks | Approved access workflow remains available |
| E3 — Infrastructure review | A scheduled infrastructure change interrupted an intended replication dependency |
| E4 — Recovery-owner review | Recovery readiness needs review; no failover has been authorized |

## Hypothesis analysis
- Primary outage: not supported by E2.
- Recovery dependency interruption: supported by E1 and E3.
- False alert: remain open until supported monitoring confirms actual state.

## Simulated RCA
The infrastructure maintenance plan did not include the required recovery-path post-change check.

## Corrective action (illustrative)
Escalate to the continuity and Vault owners; restore the confirmed dependency using approved procedures. Do not promote the recovery Vault, trigger failover or alter recovery parameters for diagnosis.

## Expected validation
Supported monitoring confirms replication freshness and applicable consistency indicators against agreed criteria. Owners assess residual recovery risk. Record actual RPO/RTO only after a measured, approved exercise.

## Prevention
Add replication readiness validation to dependency changes and ensure alert ownership and escalation thresholds are documented.
