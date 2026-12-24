# 00 | Incident triage and isolation

## Goal
Identify the impact, affected component and most useful next evidence without disrupting production.

## Intake checklist

- Who is affected? One account, one Safe, one target group, one site, or many users?
- Which workflow fails? Login, account visibility, credential verify/change/reconcile, session launch, application retrieval, or recovery monitoring?
- When did it start? Record time zone and last successful operation.
- What changed? Check authorized change, deployment, certificate, identity, target service and network records.
- Is there a suspected security incident, evidence-integrity concern or broad outage? Follow your incident response and escalation process immediately.

## Decision table

| Observed scope | Start with | Evidence to compare |
| --- | --- | --- |
| Many PAM workflows fail | [Vault](01-Digital-Vault.md) | Service health, dependency alerts, cross-component impact |
| Portal login or display only | [PVWA](02-PVWA.md) | Web status, identity service, authorization |
| Credential operations only | [CPM](03-CPM.md) | Operation stage, affected platform, processing history |
| Session launch or recording only | [PSM](04-PSM.md) | Session stage, target comparison, recording status |
| Application secret retrieval only | [CP/CCP](05-CP-CCP.md) | Application identity, status code, correlation ID |
| Recovery/replication alert | [HA/DR](06-HA-DR.md) | Replication freshness, recovery objectives, alerts |
| Symptoms began after approved change | [Upgrade / migration](07-Upgrade-Migration.md) | Pre/post baseline and change scope |

## Triage protocol

1. Classify impact, urgency and ownership using the organization's severity policy. Do not assume severity solely from component name.
2. Preserve timestamps, correlation identifiers and minimal relevant sanitized evidence. Use secure approved storage for actual diagnostic records.
3. Establish a baseline using an unaffected authorized test workflow, if feasible. Compare common versus different dependencies.
4. Develop competing hypotheses; test the least disruptive one first. Avoid guessing passwords or repeated retries.
5. Escalate if a critical shared service, security control, data integrity or recovery capability is affected.
6. Apply only approved corrective action, verify service and controls, and record residual impact.

## Closure test
A change was implemented is not proof of restoration. Record the authorized test result, pre/post symptom, monitoring state, control behavior, owner confirmation, and remaining follow-up. Use the [restoration checklist](../templates/Restoration-Checklist.md).
