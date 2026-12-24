# 06 | High availability and disaster recovery

| Symptom | Read-only checks | Escalation consideration |
| --- | --- | --- |
| Replication freshness alert | Last confirmed successful update, current alert, approved thresholds | Recovery objective at risk |
| Recovery monitor reports warning | Compare health indicators and recent approved changes | Potential reduction in recovery capability |
| Broad PAM access outage | Follow major-incident and Vault-owner procedures | Authorized continuity decision required |

## Diagnostic sequence
1. Identify the deployed availability/recovery design and the actual monitored state. Distinguish service availability from recovery-point freshness.
2. Record the time and last known healthy replication result; compare with the approved RPO and monitoring thresholds.
3. Correlate storage, connectivity, component and maintenance alerts through authorized teams.
4. Assess business impact with the service owner. Do not initiate failover, change replication modes, promote a recovery Vault or perform failback simply to see what happens.
5. Escalate threats to recovery readiness or data integrity to the designated continuity and Vault owners.

## Controlled remediation
Use the approved recovery procedure for the installed version; changes to recovery state require explicit authorization, documented checkpoints and a controlled verification plan.

## Validation
Confirm service health, replication freshness and consistency indicators using supported monitoring. Record measured RTO/RPO only when an authorized exercise has actually produced them. A resolved alert alone is not proof of recovery capability.

**Simulated RCA:** [DEMO-004](../case-studies/DEMO-004-DR-Replication.md).
