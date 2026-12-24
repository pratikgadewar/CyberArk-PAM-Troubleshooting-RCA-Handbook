# 07 | Upgrade and migration incident readiness

## Before a change
- Confirm exact source/target versions and vendor-supported compatibility and upgrade path.
- Establish a baseline: Vault/PVWA health, approved CPM and PSM workflows, authorized application retrieval, replication status where applicable.
- Review change window, backups/recovery readiness, rollback criteria, dependency owner and approval.
- Define explicit stop conditions and post-change acceptance tests.

## If a post-change problem appears
1. Correlate its first occurrence with the approved change window without assuming causation.
2. Compare the affected component’s version, health, installation/registration results and baseline with the approved record.
3. Check compatible dependencies, not just the upgraded component. Preserve evidence.
4. Determine whether the issue is isolated or multiple components are affected. Escalate security, integrity or availability impact.
5. Let the authorized change owner choose approved remediation or rollback according to the documented decision criteria and vendor path.

## Post-change acceptance matrix

| Area | Test | Observed status |
| --- | --- | --- |
| Vault | Supported service checks and authorized component behavior | Not executed |
| PVWA | Approved user login and access scope | Not executed |
| CPM | Approved test credential operation and verification | Not executed |
| PSM | Authorized session and audit metadata | Not executed |
| CP/CCP | Authorized test retrieval without revealing secret | Not executed |
| HA/DR | Health and replication readiness where applicable | Not executed |

Use [restoration checklist](../templates/Restoration-Checklist.md) to record actual results. Do not mark tests Passed until observed. No upgrade or migration is executed by this handbook.
