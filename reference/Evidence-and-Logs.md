# Evidence and log reference

Use the organization’s approved collection mechanism and vendor instructions for your installed version. Names and availability vary by product release, OS and configuration. This is a pointer to relevant categories, not a full filesystem inventory.

| Component | Examples of relevant evidence |
| --- | --- |
| Digital Vault | Service/health monitor and Vault event records |
| PVWA | Web application event records (e.g., `CyberArk.WebApplication.log`) and web-server status |
| CPM | Operation history and relevant scheduler/operation logs (e.g., `pm.log`, `pm_error.log`) |
| PSM | Broker event records and session correlation metadata (e.g., `PSMConsole.log`, `PSMTrace.log`) |
| CP/CCP | Provider audit and console records (e.g., `APPAudit.log`, `APPConsole.log`); approved web service status |
| HA/DR | Replication monitoring, recovery health and relevant owner-approved events |
| Upgrade | Approved change record, installer/registration outcomes and pre/post checks |

## Evidence collection standard

Capture the timestamp/time zone, workflow stage, scope, sanitized label, observed error category, correlation ID if approved, and relationship to recent change. Use the minimum necessary record and approved access-controlled storage.

A diagnostic record can contain sensitive data even if no password is obvious. Review for tokens, secrets, cookies, keys, usernames, internal hostnames, IP addresses, client data, credential material and recorded session content. Never post raw production logs in a public repository.

## Vendor reference

- Palo Alto Networks LIVEcommunity, [Where can I find the logs for each CyberArk product?](https://live.paloaltonetworks.com/t5/pam-self-hosted-articles/where-can-i-find-the-logs-for-each-cyberark-product/ta-p/1427490/highlight/true), consulted December 2026. Use the applicable installed-version documentation for exact collection details.

Each runbook describes general diagnostic logic and requires local validation; this reference does not validate the fictional cases.
