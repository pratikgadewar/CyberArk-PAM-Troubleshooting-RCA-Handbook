# 02 | Password Vault Web Access (PVWA)

| Symptom | Isolate | Evidence |
| --- | --- | --- |
| Portal unavailable | All users vs one device, one web instance vs shared service | Health checks, web/IIS status and approved monitoring |
| Sign-in rejected | One identity vs identity-provider population | Identity service status, authentication failure category, relevant timestamp |
| Portal works but account is absent | Same Safe/account visibility with approved test role | Authorized membership and access policy, recent change |

## Diagnostic sequence
1. Determine whether the user can reach the portal, whether the authentication step starts, and whether the failure occurs before or after sign-in.
2. Compare another approved user or instance without attempting to bypass access controls. A single denial may be expected policy behavior.
3. Inspect authorized web application and web server logs; record status, timestamp and correlation identifier without copying sensitive content.
4. Correlate identity, certificate, application and Vault dependencies against recent changes.
5. For visibility issues, have the Safe/access owner verify role and policy; do not broaden permissions to make a page appear.

## Controlled remediation
Use approved web/application troubleshooting and identity-support procedures. Restore a verified dependency or authorized baseline only after review. Do not disable MFA, certificate validation or access rules.

## Validation
A designated authorized user can sign in, see the intended resources and complete a harmless approved task. An unauthorized test identity remains restricted. Monitor for recurrence.
