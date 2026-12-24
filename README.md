# CyberArk PAM Troubleshooting & RCA Handbook

### Enterprise L2/L3 operational support · Incident analysis · Service recovery

**Author:** Pratik Gadewar  
**Role:** CyberArk PAM Consultant / IAM Engineer  
**Experience:** 8+ years in PAM and IAM

![Domain](https://img.shields.io/badge/Domain-CyberArk%20PAM-245A75)
![Focus](https://img.shields.io/badge/Focus-L2%2FL3%20Support-188076)
![Status](https://img.shields.io/badge/Examples-Simulated-orange)

## Purpose

This is an independent reference handbook demonstrating structured troubleshooting and root cause analysis approaches for enterprise CyberArk PAM support. It complements my [end-to-end PAM reference lab](https://github.com/pratikgadewar/CyberArk-PAM-End-to-End-Enterprise-Lab).

The examples incorporate common diagnostic categories across the component roles reflected in my CV. No customer incidents, real logs or production data are included. Case studies are explicitly fictional, and the handbook is not a substitute for version-specific vendor procedures.

## Incident triage workflow

![Prioritize impact, isolate scope, collect evidence, select component runbook and verify recovery](assets/incident-triage.png)

Start with the [incident triage guide](runbooks/00-Incident-Triage.md) before using a component-specific runbook.

## Troubleshooting runbooks

| Runbook | Symptom coverage | Documentation |
| --- | --- | --- |
| 01 — Digital Vault | Component connectivity, service availability, access failure | [Vault runbook](runbooks/01-Digital-Vault.md) |
| 02 — PVWA | Portal availability, sign-in failure, account visibility | [PVWA runbook](runbooks/02-PVWA.md) |
| 03 — CPM | Verification, change, reconcile and processing exceptions | [CPM runbook](runbooks/03-CPM.md) |
| 04 — PSM | Session launch, target login, recording and review | [PSM runbook](runbooks/04-PSM.md) |
| 05 — CP / CCP | Application credential retrieval, authorization and dependency errors | [CP/CCP runbook](runbooks/05-CP-CCP.md) |
| 06 — HA / DR | Replication alerts, recovery readiness, continuity | [HA/DR runbook](runbooks/06-HA-DR.md) |
| 07 — Upgrade / migration | Component compatibility, readiness and post-change validation | [Upgrade runbook](runbooks/07-Upgrade-Migration.md) |

## Simulated RCA case studies

| Case | Scenario | Documentation |
| --- | --- | --- |
| DEMO-001 | CPM change operation fails for a group of test accounts | [Read case](case-studies/DEMO-001-CPM-Change-Failure.md) |
| DEMO-002 | PSM sessions fail for one target group | [Read case](case-studies/DEMO-002-PSM-Connectivity.md) |
| DEMO-003 | Application credential retrieval denied after certificate change | [Read case](case-studies/DEMO-003-CCP-Access-Denied.md) |
| DEMO-004 | DR replication freshness alert | [Read case](case-studies/DEMO-004-DR-Replication.md) |

## Reference & reusable templates

- [Symptom-to-component diagnostic matrix](reference/Symptom-Matrix.csv)
- [Evidence and log guide](reference/Evidence-and-Logs.md)
- [Incident intake template](templates/Incident-Intake.md)
- [Root cause analysis template](templates/RCA-Template.md)
- [Service restoration checklist](templates/Restoration-Checklist.md)
- [Vendor escalation handoff](templates/Escalation-Handoff.md)

## Operational principles

Read-only diagnosis first; preserve relevant evidence; distinguish correlation from root cause; change only with approval; test with authorized identities; validate end-to-end recovery; record prevention actions.

**Scope and safety:** Personal educational project, not an employer runbook or live incident report. All sample identifiers and case details are fictional. Never publish real credentials, session recordings, keys, internal endpoints, sensitive configuration or customer logs. Always use authorized vendor documentation for the installed version, and follow organizational change, major incident and security procedures.
