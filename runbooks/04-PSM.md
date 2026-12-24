# 04 | Privileged Session Manager (PSM)

## Identify the failing stage
Request / authorization → broker initiation → target connection → session operation → session closure / audit review.

| Symptom | Isolate | Evidence |
| --- | --- | --- |
| Connect action not available | Authorization and supported connection-component assignment | Approved policy, user role and account metadata |
| Session opens then disconnects | Broker-to-target stage vs target-side authentication | PSM session metadata, connector/target owner evidence |
| One target group fails | Compare same broker with unaffected approved target group | Dependency health, change history |
| Recording not visible | Session completion, recording status, authorized reviewer role | Recording metadata and policy; no recording export |

## Diagnostic sequence
1. Record the user/target group using sanitized identifiers, connection type, time and failure stage.
2. Determine whether request authorization succeeded. If denied, verify that the denial is not intentional.
3. Compare an approved session on a different target or equivalent instance. Correlate PSM session and target events.
4. Review supported connector mapping, target service and trust/dependency changes with designated owners.
5. If session control or recording integrity is impaired, escalate promptly; do not bypass recording or connect directly as a workaround.

## Controlled remediation
Restore the confirmed authorized dependency or supported configuration via a controlled change. Never weaken endpoint controls, session isolation, recording or permissions to achieve connection success.

## Recovery validation
Authorized test session launches, performs a harmless approved task, terminates normally and produces expected reviewable evidence. An unapproved identity remains denied as policy requires.

**Simulated RCA:** [DEMO-002](../case-studies/DEMO-002-PSM-Connectivity.md).
