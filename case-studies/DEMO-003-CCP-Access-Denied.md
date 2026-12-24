# DEMO-003 | Application credential retrieval denied

> SIMULATED CASE STUDY — fictional evidence and expected outcome. The described records are not live CCP output.

## Incident summary
One lab application experiences authorization denial after an approved application certificate renewal. Other authorized integrations remain healthy.

| Evidence | Simulated observation |
| --- | --- |
| E1 — Application status | Retrieval returns an authorization-denial category; no response body retained |
| E2 — Provider comparison | Other authorized test applications remain functional |
| E3 — Change review | Certificate renewal completed shortly before the denial |
| E4 — Owner review | The application's approved trust/identity mapping no longer corresponds to its renewed certificate |

## Hypothesis analysis
- Common provider outage: weakened by E2.
- Account lookup issue: not supported by the denial category and identity review.
- Application identity/trust mismatch: supported by E3–E4.

## Simulated RCA
The application renewal workflow omitted a coordinated review of its approved credential-provider identity mapping.

## Corrective action (illustrative)
Application and PAM owners jointly verify the intended application identity and update its supported mapping under approved change. Do not disable certificate checks, broaden permissions or expose any retrieved credential.

## Expected validation
Authorized application completes retrieval without printing or recording a secret; an unapproved test identity is denied.

## Prevention
Document certificate lifecycle dependencies, expiry ownership, coordinated renewal and pre/post integration checks.
