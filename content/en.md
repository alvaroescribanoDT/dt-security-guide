# EN · Security with Dynatrace guide (12 pages)

> Convention: `[SCREENSHOT NN]` = screenshot you will provide (see `screenshots-needed.md`). `{DPS}` = fixed footer with the consumption disclaimer on every page.

## Fixed footer {DPS}
The Dynatrace capabilities described in this guide (security, Dynatrace Assist, DQL queries and automation) are billed by consumption under the Dynatrace Platform Subscription (DPS). Enabling or using them may generate additional consumption. Check your contract and DPS usage dashboards, or talk to your account team, before enabling them at scale.

**Unofficial informational document:** this is not an official Dynatrace publication and does not constitute advice, warranty or contractual commitment. Features, names and consumption terms may change: refer to the official documentation and your contract. Content is provided "as is"; its author accepts no liability for its use.

---

## P1 · Cover
**Title:** Protect your business with Dynatrace
**Subtitle:** A practical guide to detect vulnerabilities, stop attacks, improve your security posture and analyze your data with Dynatrace Assist
**Notice:** Unofficial informational document

---

## P2 · Why now
**Headline:** What is vulnerable, what is under attack and what is misconfigured
**Text:** Modern applications rely on hundreds of third-party libraries, containers and cloud services. Each one widens the attack surface, and attackers exploit vulnerabilities within days. Dynatrace already sees your environment at runtime: it can tell you what is vulnerable, what is being attacked and what is misconfigured.

**The 4 layers:**
1. **Vulnerabilities** — Which vulnerable libraries and runtimes do I have in production? → *Vulnerabilities* app
2. **Attacks** — Is someone trying to exploit them right now? → *Threats & Exploits* app
3. **Posture** — Do my Kubernetes clusters and configuration follow best practices? → *Security Posture Management* app
4. **Logs, traces and AI-powered analysis** — Hunt for other attack signals and ask in natural language → *Dynatrace Assist*, *Notebooks*, *Workflows*

**Key message:** Security built on the data you already have in the platform
**Formula:** Vulnerabilities + Attacks + Posture + Logs and traces = Risk in context

---

## P3 · Before you start
**Headline:** Requirements and consumption
**Checklist:**
- ☐ OneAgent installed on hosts / Dynatrace Operator on Kubernetes
- ☐ Permissions to change *Settings* and access to the security apps
- ☐ For KSPM (part of Security Posture Management): Dynatrace Operator 1.5.0 or later (Node Configuration Collector recommended)
- ☐ Decide the initial scope: a pilot host group / cluster before enabling everywhere
- ☐ Plan a restart of the monitored processes: code-level detection and RAP take effect after processes are restarted

**For Dynatrace Assist in agentic mode:**
- ☐ *Settings* → *Dynatrace Intelligence* → *Generative and agentic AI*: turn on *Enable generative AI* and *Enable agentic AI* (you need the Setting Reader and Setting Writer policies to see the page)
- ☐ User permissions for Assist, for example `ai:operator:execute`, `mcp-gateway:servers:invoke`, `davis-copilot:conversations:execute` and `davis-copilot:dql2nl:execute`, plus read access to the Grail data you want to query
- ☐ Decide which buckets or tables Assist can query (environment-aware queries are opt-in and support exclusions)

**How it is billed:**
| Capability | Consumption unit (DPS) |
|---|---|
| Runtime Vulnerability Analytics (RVA) | GiB-hours of memory of monitored hosts |
| Runtime Application Protection (RAP) | GiB-hours of memory of monitored hosts |
| Security Posture Management (includes KSPM) | Host-hours |
| Dynatrace Assist in the UI (chat, Notebooks, Dashboards) | No separate license; the DQL queries it runs consume based on data scanned |
| Agentic use outside the UI (AI actions in Workflows, API, MCP) | AI Units, plus the queries that are executed |
**Highlighted disclaimer:** These capabilities, and agentic use of Assist outside the UI, generate DPS consumption. Start with a limited scope, measure consumption, then expand. You can see it in *Account Management → Subscription* and in the "Usage – Application Security" dashboard.

---

## P4 · Vulnerabilities (1/2): turn it on
**App:** Vulnerabilities · **Capability:** Runtime Vulnerability Analytics (RVA)
**Headline:** Discover which vulnerable libraries are actually running
**Steps:**
1. Open *Settings* → *Analyze and alert* → *Application security* → *Vulnerability analytics*. `[SCREENSHOT 01]`
2. Enable detection environment-wide, or limit it by host group / Kubernetes namespace to start.
3. Wait a few minutes and open the **Vulnerabilities** app. `[SCREENSHOT 02]`

**What you get:**
- **Full visibility:** vulnerabilities in third-party libraries, runtimes and your own code (third-party and code-level), always linked to the affected entities: processes, services, hosts and pods.
- **Risk context:** internet exposure, reachable sensitive data and whether the vulnerable function is actually used at runtime, so you know which ones really matter.
- **Follow-up to closure:** status, evolution and exploit attempts for each vulnerability, so you know who has to act and whether it is already fixed.

---

## P5 · Vulnerabilities (2/2): prioritize
**Headline:** From 1,000 CVEs to the 10 that matter
**Dynatrace Security Score (DSS):** starts from CVSS and adjusts it for internet exposure, reachable sensitive data, and whether the vulnerable function is used at runtime. Scale 0.1 – 10.
**How to use it:**
- Sort by *Dynatrace Security Score* and filter by *Critical*/*High*. `[SCREENSHOT 03]`
- Open the details: the score-relevant signals (internet exposure, reachable data, vulnerable functions in use), status and remediation. `[SCREENSHOT 04]`
- Use *Security Advisor* to fix first what reduces risk the most: a single upgrade can close several critical vulnerabilities. `[SCREENSHOT 05]`
**Callout:** Dynatrace identifies and monitors; your team applies the fix (upgrade the library, patch).

---

## P6 · Attacks (1/2): turn it on
**App:** Threats & Exploits · **Capability:** Runtime Application Protection (RAP)
**Headline:** Detect and block attacks against your applications
**Steps:**
1. Open *Settings* → *Analyze and alert* → *Application security* → *Application protection*. `[SCREENSHOT 06]`
2. Turn on *Runtime Application Protection* and restart your processes for it to take effect. Default rules start in **Monitor** mode: incoming attacks are only detected.
3. Once you have validated there are no false positives, switch to **Block** to stop attacks. Use *Allowlist rules* to exclude legitimate traffic.
**What it detects:** SQL injection, command injection, SSRF, JNDI injection (e.g. Log4Shell), and more.
**What you get:**
- **Runtime detection:** attacks against your applications detected while they happen, not after the fact.
- **Gradual control:** start in Monitor and move to Block in a controlled way, per technology or process group.
- **Context:** every attack is linked to the affected entities and to the related vulnerabilities.

---

## P7 · Attacks (2/2): investigate
**Headline:** See who is trying to exploit your vulnerabilities, in real time
**How to investigate it:**
1. Open **Threats & Exploits** and review the detection findings by severity, type (SSRF, SQL injection…) and time. `[SCREENSHOT 07]`
2. Open a finding: the actor (IP) and its prevalence, the affected object and the related entities (process, host, container, cluster). `[SCREENSHOT 08]`
3. Use *Explain finding* to get a natural-language explanation.

---

## P8 · Posture: Security Posture Management
**App:** Security Posture Management · **Includes:** Kubernetes Security Posture Management (KSPM)
**Headline:** Continuous secure configuration across your clusters
**Steps:**
1. Configure KSPM in your `DynaKube` (Operator ≥ 1.5.0). From 1.9.0 it is enabled automatically the first time a DynaKube with KSPM configured is deployed.
2. If it was not enabled automatically, open *Settings* → *Analyze and alert* → *Application security* → *Kubernetes Security Posture Management* and turn on *Enable Security Posture Management* (for the environment or per cluster).
3. Open **Security Posture Management**: compliance by standard (Security Essentials, CIS, DISA STIG, DORA, NIST) and by severity. `[SCREENSHOT 10]`
4. In *Assessment results*, open a failed rule: assessed resources, relevant configuration properties and *Explain assessment*. `[SCREENSHOT 11]`
**What it detects:** misconfigurations, hardening and potential violations of recognized benchmarks.
**Note:** coverage per cluster up to 100 nodes and 3,000 pods.

---

## P9 · Dynatrace Assist (1/2): ask
**Headline:** Ask Assist about your security signals
**Text:** Use **Dynatrace Assist** to query in natural language what *Vulnerabilities*, *Threats & Exploits* and *Security Posture Management* see, and also your logs, traces and metrics in Grail. It generates and explains the DQL query so you can verify it and save it to a *Notebook* or *Dashboard*.
| I want to know… | Ask Assist |
|---|---|
| § Signals from the security apps | |
| What is urgent | "Which critical vulnerabilities are internet-exposed and have vulnerable functions in use?" |
| Which libraries | "Which vulnerable libraries affect my production services?" |
| Are we under attack | "Show me attacks detected in the last 24 hours by type and service" |
| K8s posture | "Which clusters fail high-severity rules and why?" |
| Summary | "Summarize my security posture this week" |
| § Logs and traces: other attack vectors | |
| Traffic spikes (DoS, scraping, credential stuffing) | "Were there anomalous request spikes on the login service in the last 24 hours? From which IPs?" |
| Endpoint scanning | "Show me the endpoints with the most 404 responses in the last hour and the IPs requesting them" |
| Brute force | "Which IPs accumulate the most 401 or 403 responses against the same endpoint?" |
| Sensitive data in logs | "Search the logs for credit card patterns, tokens, passwords or API keys" |
| Injection attempts | "Are there requests with SQL injection or path traversal patterns in URLs or parameters?" |
| Indicators of compromise (IoC) | "Do any of these IPs or domains appear in my logs or traces?" |
**Recommended flow:** Ask → review the DQL query and validate the result → save it in a Notebook → automate the alert with a Workflow
**Note:** DQL queries over logs and traces consume DPS based on the volume of data scanned (except queries included in log buckets with *Retain with Included Queries*). Narrow the time range and filter early to reduce it.

---

## P10 · Dynatrace Assist (2/2): examples
**Headline:** From question to answer, with the query in plain sight
**Text:** Assist replies with a summary, the affected entities and the DQL query it ran, so you can verify the result before acting. These are two separate conversations, shown as independent examples.
**What to look at:**
- **Security context:** on the left, critical vulnerabilities exposed to the internet with vulnerable functions in use, plus the affected processes and workloads.
- **Visible query:** the *Run query* step lets you review the DQL before trusting the result.
- **Logs and traces:** on the right, a different conversation detects anomalous request spikes on login routes and the source IPs. `[SCREENSHOT 12]`

---

## P11 · From finding to action
**Headline:** Automate the response and measure progress
**Platform building blocks:**
- **Workflows** — automate alerts and actions when a problem or security finding appears. For example, the *Security Association Agent* template correlates Davis problems with the security findings of the affected entities and notifies via Slack and email above a score threshold (it uses generative AI, so it consumes AI Units). `[SCREENSHOT 13]`
- **Notebooks** — investigate with DQL over security events.
- **Dashboards** — the *Vulnerability risk exposure* (Ready-made) dashboard summarizes vulnerabilities, affected processes and packages, filterable by host, cluster and namespace. `[SCREENSHOT 14]`
**30-day plan:**
| Week | Goal |
|---|---|
| 1 | Enable RVA on a pilot scope and review DPS consumption |
| 2 | Enable RAP in Monitor mode and Security Posture Management (KSPM) on one cluster |
| 3 | Build alerting Workflows and a security Dashboard |
| 4 | Move RAP to Block where appropriate, widen scope and define KPIs (e.g. time to remediate) |

---

## P12 · More information
**Headline:** Security with context, on the same platform
**Why Dynatrace:**
1. **One platform** — Observability and security share data, topology and context: no silos, no tools to correlate by hand.
2. **Prioritized by real risk** — Dynatrace Security Score combines severity with the exposure and runtime usage of each vulnerability.
3. **From detection to action** — Dynatrace Assist, Notebooks and Workflows turn a finding into a response, without leaving the platform.
**Where to keep learning:**
| Resource | Where to find it |
|---|---|
| Security documentation | docs.dynatrace.com/docs/secure |
| Dynatrace blog | dynatrace.com/news/blog |
| Dynatrace Community | community.dynatrace.com |
| Dynatrace University | university.dynatrace.com |
| Try Dynatrace in a demo environment | dynatrace.com/signup |
