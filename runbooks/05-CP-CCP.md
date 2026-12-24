# 05 | Credential Provider / Central Credential Provider

| Symptom | Isolate | Evidence |
| --- | --- | --- |
| Application cannot connect to retrieval service | Reachability/trust stage, affected application, provider health | Approved monitoring, redacted status and timestamp |
| Application request denied | Application identity, authorization and account scope | Access review, certificate lifecycle, provider audit metadata |
| Application receives unexpected retrieval error | Request matching, account metadata, provider dependency | Correlation ID, result category, authorized configuration review |

## Diagnostic sequence
1. Record approved application label, time, environment and failure category. Do not capture a response body that can contain a credential.
2. Distinguish inability to reach the provider from a valid authorization denial and from an account lookup problem.
3. Correlate service logs and provider audit records with application-owner observations.
4. Review application identity, intended account scope and recent trust/certificate changes with authorized owners.
5. Do not disable certificate validation, relax application authentication or print credentials to test.

## Controlled remediation
Restore the application’s verified approved configuration or authorization after review. Do not grant broad Safe membership. An authorization change must match the approved application identity and intended credential only.

## Recovery validation
The authorized application completes a test retrieval/workflow without exposing a secret. A deliberately unapproved test identity remains denied. Document result status, not secret contents.

**Simulated RCA:** [DEMO-003](../case-studies/DEMO-003-CCP-Access-Denied.md).
