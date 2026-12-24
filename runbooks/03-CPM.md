# 03 | Central Policy Manager (CPM)

## Separate the operation
Verification checks the managed credential; change rotates it according to supported policy; reconciliation is a controlled recovery workflow requiring appropriate authority. Do not treat them as interchangeable or run reconciliation reflexively.

| Symptom | First comparison | Possible category |
| --- | --- | --- |
| Verify fails for one account | Authorized account state vs known-good account on same platform | Credential state, target or authorization |
| Change fails for a target group | Compare affected platform/targets with unaffected group | Target policy, reachability, platform configuration |
| Reconciliation cannot complete | Confirm approved reconciliation prerequisites and dependency ownership | Recovery-account permission or supported configuration |
| Operations queue without progress | Determine whether one account, one platform or wider component is affected | Processing schedule, service health, capacity, dependency |

## Diagnostic sequence
1. Record operation type, account label, platform label, time, error category and affected scope.
2. Check operation history and CPM health. Compare a known-good authorized test account with the same workflow.
3. Correlate relevant CPM logs with the target owner’s evidence and recent platform/target changes.
4. Confirm expected account, target and platform mapping. Have the authorized owner verify target state and applicable password policy.
5. If lockout, drift, reconciliation or dependent service risk exists, stop retries and escalate under approved policy.

## Controlled remediation
Correct the verified mapping, dependency or approved policy through reviewed change management. Perform credential changes only within the authorized test or production change procedure, using the appropriate owner approval. Never expose a password or repeatedly retry a failing account.

## Recovery validation
Document the approved operation’s observed result, its follow-up verification, service dependencies and monitoring. Confirm that the corrective action did not unexpectedly alter unrelated accounts.

**Simulated RCA:** [DEMO-001](../case-studies/DEMO-001-CPM-Change-Failure.md).
