# To verify before sending to customers

Content was written from the public documentation (docs.dynatrace.com) and from screenshots of a demo tenant. Points worth confirming:

| # | Topic | Status |
|---|-------|--------|
| 1 | Settings paths for RVA, RAP and Security Posture Management | Checked against docs and screenshots (RVA, RAP, SPM) |
| 2 | Consumption units: RVA/RAP in GiB-hours of host memory, SPM in host-hours | Pending: confirm against the current rate card |
| 3 | Name of the "Usage – Application Security" dashboard (P3) | Pending |
| 4 | KSPM: Operator ≥ 1.5.0, automatic enablement from 1.9.0 | Checked against docs |
| 5 | Assist prompts (P9): test them and keep only the ones that answer well | Pending |
| 6 | Attack types detected by RAP (SQLi, command injection, SSRF, JNDI) | Pending |
| 7 | KSPM limits: 100 nodes / 3,000 pods per cluster | Checked against docs |
| 8 | Consumption of DQL queries over logs and traces (per GiB scanned); the OTel licensing docs are inconsistent (Traces vs Logs) | Pending |
| 9 | Assist in the UI has no separate license; API, MCP and AI actions in Workflows use AI Units | Pending: minimum version and rate card |
| 10 | Agentic Assist: Settings → Dynatrace Intelligence → Generative and agentic AI, Setting Reader/Writer policies and the minimum permissions listed in P3 | Pending in a tenant |
| 11 | Process restart after enabling code-level detection and RAP (P3, P6) | Checked against docs |
| 12 | Deep monitoring is required by RVA/RAP according to the docs: confirm the OneAgent requirement (Full-Stack?) | Pending |
| 13 | The *Security Association Agent* template and the *Vulnerability risk exposure* dashboard are available in any tenant and version | Pending |
| 14 | Use of the Dynatrace logo and typeface in an "unofficial" document | Pending: marketing/legal |
| 15 | SDR edition: marketing approval for publishing on social media | Pending |

## Screenshot data
All screenshots come from a demo tenant (the *unguard* application). The full guide's screenshots contain private IPs, internal hostnames (`*.ec2.internal`, `eks-live`) and public scanner IPs; review before distributing outside the company. The SDR edition avoids them except for the two Assist screenshots on page 5, which show demo-tenant names (*unguard-*, `eks-live`) and public scanner IPs; blur them if the guide is going to be posted publicly.

## Possible out-of-scope modules
| Module | When to include it |
|--------|--------------------|
| Compliance Assistant (DORA) | Financial / EU customers |
| IoC hunting with DQL over logs and traces | Customers with a recent incident or a SOC |
| Cloud posture (AWS/Azure/GCP) | Multicloud customers; verify availability |
