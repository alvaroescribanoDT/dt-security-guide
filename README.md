# Dynatrace Security Guide (ES · EN · PT)

A 12-page PDF guide for technical customers on using Dynatrace for security: detecting vulnerabilities (RVA), blocking attacks (RAP), reviewing Kubernetes posture (Security Posture Management / KSPM) and analyzing risk with Dynatrace Assist. Light theme, Dynatrace Corporate 2026 look and feel, and a DPS consumption disclaimer plus an "unofficial document" disclaimer on every page.

> **Unofficial informational document.** This is not a Dynatrace publication. The repository contains brand fonts, logos and backgrounds, so keep it **private**.

## Output
`build/guia-seguridad-es.pdf`, `build/guia-seguridad-en.pdf`, `build/guia-seguridad-pt.pdf`

| Page | Content |
|------|---------|
| 1 | Cover |
| 2 | What is vulnerable, what is under attack and what is misconfigured (4 layers) |
| 3 | Requirements, agentic Assist and how it is billed |
| 4–5 | Vulnerabilities: enabling and prioritizing (Dynatrace Security Score) |
| 6–7 | Attacks: enabling (RAP) and investigating (Threats & Exploits) |
| 8 | Posture: Security Posture Management (KSPM) |
| 9–10 | Dynatrace Assist: prompts and examples |
| 11 | From finding to action: Workflows, Notebooks, Dashboards and a 30-day plan |
| 12 | More information |

## SDR edition (lead generation)
A short, 6-page, value-focused version with no configuration steps, meant to be shared with prospects or on social media. It only uses screenshots without IPs or hostnames (`screenshots/sdr/`) and a reduced footer.

`build/guia-sdr-es.pdf`, `build/guia-sdr-en.pdf`, `build/guia-sdr-pt.pdf`

```bash
python3 build/assist_cards.py       # Assist prompt cards (screenshots/sdr/05.<lang>.png)
python3 build/build.py sdr          # SDR edition, all three languages
```
Content lives in `content/sdr/<lang>.md`; supporting copy (LinkedIn post and short message) is in `content/sdr/social-copy.md`. Get marketing approval before publishing on social media.

## Structure
```
content/                 Per-language content (es.md, en.md, pt.md; content/sdr/ = SDR edition),
                         screenshot index and pre-distribution checklist
screenshots/             Cropped screenshots that get embedded (originals/ = uncropped; sdr/ = SDR edition)
assets/                  DTFlow fonts, logos and backgrounds (from the dt-slides skill)
build/build.py           Builds the HTML and PDF files for the three languages
build/infographic.py     Generates the Dynatrace Security Score infographic (screenshots/03.<lang>.png)
build/assist_cards.py    Generates the Assist prompt cards (SDR edition)
```

## How to build
Requirements: Python 3.10+, `playwright` (with Chromium) and `pillow` (only needed to crop screenshots).

```bash
pip install playwright pillow
playwright install chromium

python3 build/infographic.py        # only if the infographic (03) changes
python3 build/build.py              # all three languages
python3 build/build.py es           # a single language
```
The intermediate HTML files (`build/*.html`) are not versioned.

## How to edit
- **Text:** `content/<lang>.md`. Each page starts with `## P<n> · name`; fields are `**Label:** value`. Always apply changes to all three languages.
- **Screenshots:** `screenshots/NN.png`. A per-language file (`NN.<lang>.png`) takes precedence. Capture 12 uses `12-1-<lang>.png` and `12-2-<lang>.png`. In the text, `` `[CAPTURA NN]` `` / `` `[SCREENSHOT NN]` `` marks where each one goes; without an image a placeholder is drawn.
- **Pages with natural-size images:** 6, 7, 8, 10 and 11 (`nat` in `build.py`). If you add text, crop the image so the legal footer stays visible, and after every change check that the last footer line is not cut off.

## Writing conventions
- Product and UI names exactly as they appear in the platform (*Settings*, *affected entities*, *Block*…), also in ES and PT.
- General concepts in the language of the document (SQL injection, false positives, remediation). "Librerías" in ES and "bibliotecas" in PT.
- Dynatrace Security Score (DSS), not "Davis".
- Box colors: pink = consumption, teal = information, blue = best practice, purple = key message.

## Before distributing
See `content/verify-in-tenant.md` (items still to verify, and a note on the screenshot data).
