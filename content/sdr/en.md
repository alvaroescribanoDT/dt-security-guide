# EN · Security with Dynatrace guide, SDR edition (6 pages)

## Fixed footer {DPS}
The capabilities described are billed by consumption under the Dynatrace Platform Subscription (DPS); check with your account team before enabling them at scale.

**Unofficial informational document:** it does not constitute advice, warranty or contractual commitment; features and terms may change. Refer to the official Dynatrace documentation.

---

## P1 · Cover
**Title:** Protect your business with Dynatrace
**Subtitle:** How to use the data Dynatrace already has about your environment to know what is vulnerable, what is under attack and what is misconfigured
**Notice:** Unofficial informational document

---

## P2 · Why now
**Headline:** Too many alerts, too little clarity
**Text:** Your applications rely on hundreds of third-party libraries, containers and cloud services. Each one widens the attack surface, and attackers exploit vulnerabilities within days. Dynatrace already sees your environment at runtime, so it can tell you what is vulnerable, what is being attacked and what is misconfigured.

**The 4 layers:**
1. **Vulnerabilities** — Which vulnerable libraries and runtimes do I have in production? → *Vulnerabilities* app
2. **Attacks** — Is someone trying to exploit them right now? → *Threats & Exploits* app
3. **Posture** — Does my Kubernetes follow best practices? → *Security Posture Management* app
4. **Logs, traces and AI** — Hunt for other attack signals and ask in natural language → *Dynatrace Assist*

**Key message:** Security built on the data you already have in the platform
**Formula:** Vulnerabilities + Attacks + Posture + Logs and traces = Risk in context

---

## P3 · Prioritize
**Headline:** From 1,000 CVEs to the 10 that matter
**Text:** The Dynatrace Security Score starts from CVSS and adjusts it with what happens in your environment: whether the vulnerability is reachable from the internet, whether it can reach sensitive data and whether the vulnerable function is actually used.
**What you get:**
- **Less noise:** your team starts with what can really be exploited in your environment, not with what only looks severe on paper. `[SCREENSHOT 01]`
- **Every vulnerability, in context:** affected processes, services, hosts and pods, plus status and evolution. `[SCREENSHOT 02]`
- **Higher-impact fixes:** *Security Advisor* shows which upgrade closes the most critical vulnerabilities at once.
**Callout:** Dynatrace identifies and prioritizes; your team applies the fix.

---

## P4 · Attacks and posture
**Headline:** See what is under attack and what is misconfigured
**Attacks in real time:**
- **Runtime detection:** SQL injection, command injection, SSRF or JNDI detected while they happen, not after the fact. `[SCREENSHOT 03]`
- **Gradual control:** start in Monitor mode and switch to Block once validated.
- **Context:** every attack is linked to the affected entities and to the related vulnerabilities.
**Secure configuration in Kubernetes:**
- **Continuous review:** your clusters against recognized benchmarks (CIS, DISA STIG, NIST, DORA). `[SCREENSHOT 04]`
- **Clear priorities:** by severity and affected resource, with an explanation of how to fix it.

---

## P5 · Ask and act
**Headline:** Ask your data and automate the response
**Text:** With **Dynatrace Assist** you can query in natural language what the security apps see, and also your logs, traces and metrics. It generates and explains the DQL query so you can verify it before acting.
**What it is for:**
- **Investigate faster:** traffic spikes, endpoint scanning, brute force, sensitive data in logs or indicators of compromise, without writing the query by hand. `[SCREENSHOT 05]` `[SCREENSHOT 12]`
- **Go from finding to action:** save the query in a *Notebook* and automate alerts with a *Workflow*, which runs the query and notifies via Slack or email.
**Key message:** From question to alert, with Workflows
**Formula:** Question + DQL query + Workflow = Automated alert

---

## P6 · Next step
**Headline:** Security with context, on the same platform
**Why Dynatrace:**
1. **One platform** — Observability and security share data, topology and context: no silos, no tools to correlate by hand.
2. **Prioritized by real risk** — Dynatrace Security Score combines severity with the exposure and runtime usage of each vulnerability.
3. **From detection to action** — Dynatrace Assist, Notebooks and Workflows turn a finding into a response, without leaving the platform.
**Take the next step:**
| I want to… | Where |
|---|---|
| Try Dynatrace in a demo environment | dynatrace.com/signup |
| Talk to a specialist | dynatrace.com/contact |
| Explore the security platform | dynatrace.com/platform/application-security |
| Read the documentation | docs.dynatrace.com/docs/secure |
