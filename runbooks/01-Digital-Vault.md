# 01 | Digital Vault troubleshooting

## First question
Is the failure shared by multiple independent PAM components or confined to a single component identity or operation?

| Symptom | Read-only checks | Possible categories |
| --- | --- | --- |
| Several component workflows unavailable | Compare service monitoring, incident timing, dependency alerts and last successful transactions | Vault availability, shared dependency, connectivity |
| One component cannot connect | Compare its health and authorized connection settings with an unaffected component; correlate timestamps | Component-specific connectivity, identity state, trust/configuration |
| Account or Safe access denied | Check approved role, membership, requested action and recent access change | Authorization or scope, not necessarily service failure |

## Diagnostic sequence
1. Identify affected component(s), location and last known successful operation. Separate widespread impact from an isolated access denial.
2. Obtain Vault health status and relevant event or application log excerpts through the authorized administrator. Correlate with component records over the same interval.
3. Review approved monitoring and dependency status; request an authorized connectivity check from the proper team.
4. Check recent maintenance and component-identity changes. Confirm findings against the approved baseline rather than exposing authentication material.
5. Escalate systemic or security-sensitive issues to the Vault platform owner and major incident team.

## Controlled remediation
Restore verified dependent services or authorized configuration via a reviewed change. Vault recovery, identity changes, service restarts, backups and recovery keys require designated owners and exact vendor procedures. Do not disable controls or use recovery credentials as a troubleshooting shortcut.

## Recovery validation
- Authorized access succeeds through PVWA.
- A designated test account's approved credential-management operation succeeds.
- An approved PSM session succeeds where applicable.
- Monitoring and recovery indicators return to the agreed baseline.
- Any authorization-denial test remains denied as intended.

**Evidence:** Vault service health, relevant event metadata, component comparison, approved change and post-restoration checks. See [Evidence and Logs](../reference/Evidence-and-Logs.md).
