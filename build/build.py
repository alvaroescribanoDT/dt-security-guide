#!/usr/bin/env python3
"""Build the Dynatrace security guide PDFs (es/en/pt) from content/*.md.

Usage: python3 build/build.py [sdr] [es en pt]
  "sdr" builds the short, value-focused edition from content/sdr/ (screenshots/sdr/).
Screenshots: put screenshots/NN-anything.png and they replace the placeholders.
"""
import base64, glob, html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
OUT = ROOT / "build"
EDITION = "sdr" if "sdr" in sys.argv[1:] else "full"
CONTENT = ROOT / "content" / ("sdr" if EDITION == "sdr" else "")
SHOTS = ROOT / "screenshots" / ("sdr" if EDITION == "sdr" else "")

TITLE_LABELS = {"Titular", "Título", "Headline", "Title"}
SUB_LABELS = {"Subtítulo", "Subtitle"}
TAG_LABELS = {"Etiqueta", "Tag"}
NOTICE_LABELS = {"Aviso", "Notice"}
DISCLAIMER_LABELS = {"Disclaimer destacado", "Highlighted disclaimer", "Aviso em destaque"}
INFO_LABELS = {"Dynatrace Security Score (DSS)"}
KEY_LABELS = {"Mensaje clave", "Key message", "Mensagem-chave"}
FORMULA_LABELS = {"Fórmula", "Formula"}
CALLOUT_LABELS = {"Tip", "Callout", "Destaque", "Mensaje clave", "Key message", "Mensagem-chave",
                  "Takeaway", "Idea fuerza", "Ideia-força", "Buena práctica", "Good practice",
                  "Boa prática", "Nota", "Note", "Concepto clave — Dynatrace Security Score (DSS)",
                  "Key concept — Dynatrace Security Score (DSS)", "Conceito-chave — Dynatrace Security Score (DSS)"}
SHOT_RE = re.compile(r"\s*`\[(?:CAPTURA|SCREENSHOT) (\d+)\]`")
LANG_NAMES = {"es": "Español", "en": "English", "pt": "Português"}
SHOT_WORD = {"es": "Captura", "en": "Screenshot", "pt": "Captura"}


def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode()


def inline(text):
    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w/@.\"=>-])((?:[a-z0-9-]+\.)*dynatrace\.com(?:/[\w\-./]*[\w/])?)",
               lambda m: '<a href="https://%s%s">%s</a>' % ("" if m.group(1).count(".") > 1 else "www.", m.group(1), m.group(1)), t)
    return t


# ---------------------------------------------------------------- parsing
def parse(lang):
    text = (CONTENT / f"{lang}.md").read_text(encoding="utf-8")
    parts = re.split(r"\n---\n", text)
    footer, pages = [], []
    for part in parts:
        m = re.search(r"^## (.+)$", part, re.M)
        if not m:
            continue
        head = m.group(1).strip()
        body = part[m.end():].strip("\n")
        if "{DPS}" in head:
            footer = [" ".join(x.split()) for x in re.split(r"\n\s*\n", body.strip()) if x.strip()]
            continue
        pm = re.match(r"P(\d+) · (.+)", head)
        if pm:
            pages.append({"n": int(pm.group(1)), "name": pm.group(2), "blocks": parse_blocks(body)})
    # footer is defined before page 1 in the first chunk
    if not footer:
        m = re.search(r"## [^\n]*\{DPS\}[^\n]*\n(.+?)(?:\n---|\Z)", text, re.S)
        footer = [" ".join(m.group(1).split())] if m else []
    return footer, pages


def parse_blocks(body):
    blocks, lines, i = [], body.splitlines(), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-+", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
            continue
        if re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(re.sub(r"^\d+\. ", "", lines[i]).strip())
                i += 1
            blocks.append(("olist", items))
            continue
        if ln.startswith("- "):
            items = []
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].strip())
                i += 1
            blocks.append(("ulist", items))
            continue
        if ln.startswith("**") and " · **" in ln:
            meta = []
            for seg in ln.split(" · "):
                mm = re.match(r"\*\*(.+?):\*\*\s*(.*)", seg.strip())
                if mm:
                    meta.append((mm.group(1), mm.group(2)))
            blocks.append(("meta", meta))
            i += 1
            continue
        mm = re.match(r"\*\*(.+?):\*\*\s*(.*)$", ln)
        if mm:
            blocks.append(("field", mm.group(1), mm.group(2)))
        else:
            blocks.append(("p", ln))
        i += 1
    return blocks


def shots_hint():
    hints = {}
    f = ROOT / "content" / "screenshots-needed.md"
    if f.exists():
        for ln in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"\|\s*(\d+)\s*\|\s*P\d+\s*\|\s*(.+?)\s*\|", ln)
            if m:
                hints[m.group(1)] = m.group(2)
    return hints


# ---------------------------------------------------------------- rendering
def collect_shots(blocks):
    shots = []

    def strip(s):
        for m in SHOT_RE.finditer(s):
            shots.append(m.group(1))
        return SHOT_RE.sub("", s)

    out = []
    for b in blocks:
        if b[0] == "field":
            out.append(("field", b[1], strip(b[2])))
        elif b[0] in ("olist", "ulist"):
            out.append((b[0], [strip(x) for x in b[1]]))
        elif b[0] == "p":
            out.append(("p", strip(b[1])))
        else:
            out.append(b)
    return out, shots


def render_shot(num, lang, hints):
    if num == "12":  # two Assist captures side by side (pt reuses the English captures)
        src = "es" if lang == "es" else "en"
        figs = []
        for i in (1, 2):
            p = SHOTS / f"12-{i}-{src}.png"
            if p.exists():
                figs.append(f'<figure class="shot"><img src="{b64(str(p), "image/png")}" alt=""></figure>')
        if figs:
            return '<div class="duo">' + "".join(figs) + "</div>" if EDITION == "sdr" else "".join(figs)
    found = sorted(glob.glob(str(SHOTS / f"{num}.{lang}.*"))) or sorted(glob.glob(str(SHOTS / f"{num}[-_.]*")))
    found = [x for x in found if not re.search(r"/\d+\.(es|en|pt)\.", x) or f".{lang}." in x]
    if found:
        ext = Path(found[0]).suffix.lower().lstrip(".")
        mime = "image/jpeg" if ext in ("jpg", "jpeg") else f"image/{ext}"
        return f'<figure class="shot"><img src="{b64(found[0], mime)}" alt=""></figure>'
    hint = html.escape(hints.get(num, "").replace("**", ""))
    return (f'<figure class="shot ph"><div class="ph-in"><div class="ph-ico">▢</div>'
            f'<div class="ph-t">{SHOT_WORD[lang]} {num}</div><div class="ph-h">{hint}</div></div></figure>')


def render_page(pg, lang, footer, total, hints, assets):
    n = pg["n"]
    blocks, shots = collect_shots(pg["blocks"])
    if n == 1:
        return render_cover(blocks, assets)
    title, body = "", []
    for b in blocks:
        if b[0] == "field" and b[1] in TITLE_LABELS:
            title = b[2]
        else:
            body.append(b)
    h, after = [], []
    merged, skip = [], False
    for idx, b in enumerate(body):
        if skip:
            skip = False
            continue
        if b[0] == "field" and b[1] in KEY_LABELS:
            nxt = body[idx + 1] if idx + 1 < len(body) else None
            formula = nxt[2] if nxt and nxt[0] == "field" and nxt[1] in FORMULA_LABELS else ""
            skip = bool(formula)
            merged.append(("keyband", b[2], formula))
        else:
            merged.append(b)
    for idx, b in enumerate(merged):
        k = b[0]
        if k == "keyband":
            parts = [x.strip() for x in re.split(r"\s\+\s|\s=\s", b[2])] if b[2] else []
            f = ""
            for i, part in enumerate(parts):
                last = i == len(parts) - 1
                if i:
                    f += '<span class="op">%s</span>' % ("=" if last else "+")
                f += '<span class="term%s">%s</span>' % (" res" if last else "", inline(part))
            h.append(f'<div class="keyband"><div class="kh">{inline(b[1])}</div><div class="formula">{f}</div></div>')
            continue
        if k == "meta":
            h.append('<div class="meta">' + "".join(
                f'<span class="chip"><b>{html.escape(l)}</b> {inline(v)}</span>' for l, v in b[1]) + "</div>")
        elif k == "field":
            label, val = b[1], b[2]
            bx = box_for(label, val)
            if bx:
                (after if bx[1] else h).append(bx[0])
            elif label in ("Texto", "Text"):
                h.append(f'<p class="lead">{inline(val)}</p>')
            elif not val:
                h.append(f'<h3>{inline(label)}</h3>')
            else:
                h.append(f'<p class="fld"><span class="lbl">{inline(label)}:</span> {inline(val)}</p>')
        elif k == "p":
            h.append(f"<p>{inline(b[1])}</p>")
        elif k == "olist":
            if n in (2, total):
                h.append('<div class="cards c%d">' % len(b[1]) + "".join(card(i + 1, x) for i, x in enumerate(b[1])) + "</div>")
            else:
                h.append('<ol class="steps">' + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ol>")
        elif k == "ulist":
            if all(x.startswith("☐") for x in b[1]):
                h.append('<ul class="check">' + "".join(f"<li>{inline(x.lstrip('☐ ').strip())}</li>" for x in b[1]) + "</ul>")
            else:
                h.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in b[1]) + "</ul>")
        elif k == "table":
            rows = b[1]
            t = ('<table class="dense">' if len(rows) > 10 else "<table>") + "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
            for r in rows[1:]:
                if r[0].startswith("§") and not any(r[1:]):
                    t += f'<tr class="sec"><td colspan="{len(r)}">{inline(r[0].lstrip("§ "))}</td></tr>'
                    continue
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            h.append(t + "</tbody></table>")
    if any("dense" in x for x in h):
        g, i2 = [], 0
        while i2 < len(h):
            if h[i2].startswith('<div class="box') and i2 + 1 < len(h) and h[i2 + 1].startswith('<div class="box'):
                g.append('<div class="boxrow">' + h[i2] + h[i2 + 1] + "</div>")
                i2 += 2
            else:
                g.append(h[i2]); i2 += 1
        h = g
    shots_html = ""
    if shots:
        cls = {1: "one", 2: "two", 3: "three"}.get(len(shots), "many")
        if EDITION == "sdr":
            cls += " nat"
        else:
            if any("dense" in x for x in h) and len(shots) == 2:
                cls = "two row"
            if n == 5 and len(shots) == 3:
                cls = "three p5"
            if n == 10:
                cls = "two row nat"
            if n in (6, 7, 8, 11):
                cls += " nat"
        shots_html = f'<div class="shots {cls}">' + "".join(render_shot(s, lang, hints) for s in shots) + "</div>"
    closing = f'<div class="closing" style="background-image:url({assets["bg_cover"]})"><div class="cl">{assets["logo_white"]}</div></div>' if n == total else ""
    num = f"{n:02d}"
    return f'''<section class="page{"" if (shots or len(body) > 6) else " nos"}">
  <div class="topbar"></div>
  <header><div class="logo">{assets["logo_color"]}</div><div class="eyebrow"><span>{num}</span> {html.escape(pg["name"])}</div></header>
  <h1>{inline(title)}</h1>
  <div class="content">{"".join(h)}</div>
  {shots_html}{''.join(after)}{closing}
  <footer><div class="dps">{"".join(f"<p>{inline(x)}</p>" for x in footer)}</div><div class="pn">{n} / {total}</div></footer>
</section>'''


TAKEAWAY = {"Idea fuerza", "Ideia-força", "Takeaway"}
GOODPRACTICE = {"Buena práctica", "Good practice", "Boa prática", "Tip"}
NOTES = {"Nota", "Note"}
FIXED_AFTER = {"Callout", "Destaque"}


def box_for(label, val):
    """Return (html, place_after_screenshots) for message boxes, or None.
    Colors carry meaning (Dynatrace palette): pink = consumption/cost, teal = information,
    blue = best practice, purple = key takeaway / responsibility."""
    cap = val[:1].upper() + val[1:]
    if label in DISCLAIMER_LABELS:
        return box("pink", "$", "", cap), False
    if label in INFO_LABELS:
        return box("teal", "i", label, cap, block=True), False
    if label in FIXED_AFTER:
        return box("purple", "!", "", cap), True
    if label in TAKEAWAY:
        return box("purple", "!", label, val), False
    if label in GOODPRACTICE:
        return box("blue", "✓", label, val), False
    if label in NOTES:
        return (box("pink", "$", label, val) if "DPS" in val else box("teal", "i", label, val)), True
    return None


def box(kind, icon, title, text, block=False):
    head = ""
    if title:
        head = f"<strong>{inline(title)}</strong>" + ("<br>" if block else ": ")
    return f'<div class="box {kind}"><span class="ci">{icon}</span><div>{head}{inline(text)}</div></div>'


def card(i, text):
    m = re.match(r"(.+?)\s+—\s+(.+?)(?:\s+→\s+(.+))?$", text)
    if m and "—" in text:
        head, desc, app = m.group(1), m.group(2), m.group(3)
        return (f'<div class="card"><div class="cn">{i}</div><div class="ch">{inline(head)}</div>'
                f'<div class="cd">{inline(desc)}</div>' + (f'<div class="ca">{inline(app)}</div>' if app else "") + "</div>")
    return f'<div class="card"><div class="cn">{i}</div><div class="cd big">{inline(text)}</div></div>'


def render_cover(blocks, assets):
    f = {b[1]: b[2] for b in blocks if b[0] == "field"}
    title = next((v for k, v in f.items() if k in TITLE_LABELS), "")
    sub = next((v for k, v in f.items() if k in SUB_LABELS), "")
    tag = next((v for k, v in f.items() if k in TAG_LABELS), "")
    notice = next((v for k, v in f.items() if k in NOTICE_LABELS), "")
    return f'''<section class="page cover" style="background-image:url({assets["bg_cover"]})">
  <div class="ov"></div>
  <div class="clogo">{assets["logo_white"]}</div>
  <div class="cmid">{f'<div class="ctag">{inline(tag)}</div>' if tag else ""}<h1>{inline(title)}</h1><p>{inline(sub)}</p></div>
  <div class="cnote">{inline(notice)}</div><div class="cbar"></div>
</section>'''


CSS = """
@page { size: A4; margin: 0 }
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:#fff}
body{font-family:'DTFlow','DM Sans',Arial,sans-serif;font-weight:300;color:#1A2440;font-size:10.2pt;line-height:1.42}
a{color:#1966FF;text-decoration:none;border-bottom:1px solid rgba(25,102,255,.35)}
strong{font-weight:600} em{font-style:normal;font-weight:500;color:#1966FF}
code{font-family:'JetBrains Mono',Menlo,monospace;font-size:.85em;background:#F3F4F6;padding:0 .25em;border-radius:3px}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;break-after:page;
  padding:13mm 16mm 0 16mm;display:flex;flex-direction:column}
.topbar{position:absolute;left:0;right:0;top:0;height:3mm;background:linear-gradient(90deg,#49C2B3,#3BACF0,#1966FF,#5E28E5,#8D1CDC,#C93FDB)}
header{display:flex;justify-content:space-between;align-items:center;margin-top:3mm}
.logo svg{width:34mm;height:auto;display:block}
.eyebrow{font-weight:500;font-size:8.5pt;letter-spacing:.04em;color:#6F747F;text-transform:uppercase}
.eyebrow span{color:#1966FF;font-weight:700;margin-right:2mm}
h1{font-weight:500;font-size:22pt;line-height:1.15;margin:7mm 0 4mm;color:#1A2440}
h3{font-weight:600;font-size:10.5pt;color:#1966FF;margin:3.5mm 0 1.5mm;text-transform:none}
p{margin:0 0 2.5mm}
.fld .lbl{font-weight:600;color:#1A2440}
.meta{display:flex;gap:2.5mm;flex-wrap:wrap;margin:0 0 3.5mm}
.chip{background:#EEF3FF;color:#1A2440;border-radius:20px;padding:1mm 3.2mm;font-size:8.8pt}
.chip b{font-weight:600;color:#1966FF;margin-right:1mm}
.content{flex:0 0 auto}
ol.steps{margin:0 0 3mm;padding:0;list-style:none;counter-reset:s}
ol.steps li{counter-increment:s;position:relative;padding-left:8mm;margin-bottom:1.8mm}
ol.steps li:before{content:counter(s);position:absolute;left:0;top:.2mm;width:5.2mm;height:5.2mm;border-radius:50%;
  background:#1966FF;color:#fff;font-weight:600;font-size:8pt;text-align:center;line-height:5.2mm}
ul{margin:0 0 3mm;padding-left:5mm} ul li{margin-bottom:1.4mm}
ul.check{list-style:none;padding:0} ul.check li{padding-left:7mm;position:relative}
ul.check li:before{content:"";position:absolute;left:0;top:.8mm;width:4mm;height:4mm;border:1.4px solid #49C2B3;border-radius:1mm}
table{width:100%;border-collapse:collapse;margin:1mm 0 3.5mm;font-size:9.2pt}
th{background:#1A2440;color:#fff;font-weight:500;text-align:left;padding:1.8mm 3mm}
th:first-child{border-radius:2mm 0 0 0} th:last-child{border-radius:0 2mm 0 0}
td{padding:1.8mm 3mm;border-bottom:1px solid #E5E7EB;vertical-align:top}
tr:nth-child(even) td{background:#F9FAFB}
td:first-child{font-weight:500;width:30%}
tr.sec td{background:#EEF3FF!important;color:#1966FF;font-weight:600;font-size:8.6pt;letter-spacing:.04em;text-transform:uppercase;width:auto;padding:1.4mm 3mm;border-bottom:none}
.callout{background:#F3F4F6;border-left:1.2mm solid #1966FF;border-radius:0 2mm 2mm 0;padding:2.4mm 4mm;margin:2mm 0 3mm;font-size:9.6pt}
.callout.warn{background:#FFF;border:1.3px solid #C93FDB;border-left:1.6mm solid #C93FDB;border-radius:2mm;display:flex;gap:3mm;align-items:flex-start}
.callout.warn .ci{flex:0 0 6mm;height:6mm;border-radius:50%;background:#C93FDB;color:#fff;font-weight:700;text-align:center;line-height:6mm;font-size:9pt}
.cards{display:grid;gap:4mm;margin:2mm 0 4mm}
.cards.c4{grid-template-columns:1fr 1fr}.cards.c3{grid-template-columns:1fr 1fr 1fr}
.card{border:1px solid #E5E7EB;border-top:1.2mm solid #1966FF;border-radius:2.5mm;padding:4mm;background:#fff;box-shadow:0 1px 4px rgba(26,36,64,.08)}
.cards.c4 .card:nth-child(2){border-top-color:#5E28E5}.cards.c4 .card:nth-child(3){border-top-color:#49C2B3}.cards.c4 .card:nth-child(4){border-top-color:#C93FDB}
.cn{font-weight:100;font-size:26pt;line-height:1;color:#B0B5BD;margin-bottom:1.5mm}
.ch{font-weight:600;font-size:12pt;margin-bottom:1.5mm}
.cd{font-size:9.6pt}.cd.big{font-size:11pt;font-weight:500}
.ca{margin-top:2.5mm;font-size:8.8pt;font-weight:500;color:#1966FF}
.shots{flex:1 1 0;min-height:0;display:grid;gap:4mm;margin:1mm 0 4mm;grid-auto-rows:1fr}
.shots.one,.shots.two{grid-template-columns:1fr}.shots.two.row{grid-template-columns:1fr 1fr}
.shots.three{grid-template-columns:1fr 1fr}.shots.p5{grid-template-columns:1.66fr 1fr;grid-template-rows:auto 1fr}.shots.p5 .shot:first-child img{height:auto}.shots.p5 .shot:first-child{overflow:hidden}.shots.three .shot:first-child{grid-column:1/3}
.shot{margin:0;border-radius:2.5mm;overflow:hidden;position:relative;min-height:0;border:1px solid #D5D8DE;background:#F3F4F6;
  box-shadow:0 2px 8px rgba(26,36,64,.12)}
.shot img{width:100%;height:100%;object-fit:cover;object-position:top left;display:block}
.shot .tag{position:absolute;left:2mm;top:2mm;background:#1966FF;color:#fff;border-radius:50%;width:5.5mm;height:5.5mm;text-align:center;line-height:5.5mm;font-size:8pt;font-weight:600}
.shot.ph{border:1.5px dashed #B0B5BD;box-shadow:none;display:flex;align-items:center;justify-content:center;text-align:center}
.ph-ico{font-size:20pt;color:#B0B5BD;line-height:1}.ph-t{font-weight:600;color:#1966FF;font-size:11pt;margin-top:1mm}
.ph-h{font-size:8.2pt;color:#6F747F;padding:0 5mm;margin-top:1mm}
footer{margin:0 -16mm;padding:3.2mm 16mm 4.5mm;border-top:1px solid #E5E7EB;display:flex;gap:6mm;align-items:flex-start;background:#F9FAFB;margin-top:auto}
.dps{font-size:6.6pt;line-height:1.3;color:#6F747F;flex:1}.dps p{margin:0 0 1mm}.dps p:last-child{margin:0}.dps strong{color:#1A2440}
.pn{font-weight:500;font-size:8.5pt;color:#1966FF;white-space:nowrap}
.callout.info{border-color:#49C2B3;border-left-color:#49C2B3;background:#F2FBF9;margin:0 0 4mm;font-size:9.8pt}
.callout.info .ci{background:#49C2B3;font-family:serif;font-style:italic}
.callout.info strong{color:#1A2440;font-weight:600}
.box{display:flex;gap:3mm;align-items:flex-start;border:1.3px solid;border-left-width:1.6mm;border-radius:2mm;padding:2.6mm 4mm;margin:2mm 0 4mm;font-size:9.8pt}
.box .ci{flex:0 0 6mm;height:6mm;border-radius:50%;color:#fff;font-weight:700;text-align:center;line-height:6mm;font-size:9pt}
.box strong{color:#1A2440;font-weight:600}
.box.pink{border-color:#C93FDB;background:#FDF4FE}.box.pink .ci{background:#C93FDB}
.box.teal{border-color:#49C2B3;background:#F2FBF9}.box.teal .ci{background:#49C2B3;font-family:serif;font-style:italic}
.box.blue{border-color:#1966FF;background:#EEF3FF}.box.blue .ci{background:#1966FF}
.box.purple{border-color:#5E28E5;background:#F4F0FE}.box.purple .ci{background:#5E28E5}
.dense td{padding:1.1mm 3mm;font-size:8.8pt}.dense th{padding:1.5mm 3mm}.dense{margin-bottom:2.5mm}
.boxrow{display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-bottom:3mm}.boxrow .box{margin:0;font-size:8.8pt;padding:2.2mm 3mm}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:4mm}.duo .shot img{height:auto}
.shots.nat{flex:0 0 auto;grid-auto-rows:auto;align-content:start}.shots.nat .shot{min-height:auto}.shots.nat .shot img{height:auto}
/* pages without screenshots: use the space */
.nos .content{font-size:11.6pt;line-height:1.5}
.nos h3{font-size:12pt;margin-top:6mm}
.nos table{font-size:10.6pt}.nos td,.nos th{padding:3mm 4mm}
.nos table.dense{font-size:9.6pt}.nos table.dense td{padding:1.3mm 4mm}.nos table.dense th{padding:1.8mm 4mm}.nos .box{margin:2mm 0}
.nos .box{font-size:11pt;padding:4mm 5mm;margin:5mm 0}
.nos ul.check li,.nos ol.steps li{margin-bottom:3.2mm}
.nos .cards{gap:6mm;margin:5mm 0 7mm}.nos .card{padding:6mm}.nos .cd{font-size:11pt}.nos .ch{font-size:14pt}
p.lead{font-size:11pt}.nos p.lead{font-size:12.5pt}
.closing{flex:1;min-height:20mm;margin:3mm 0 5mm;border-radius:3mm;background:#1A2440;background-size:cover;background-position:center;display:flex;align-items:center;justify-content:center}
.closing .cl svg{width:62mm;height:auto}
.keyband{background:#1A2440;background-image:linear-gradient(120deg,#1A2440 0%,#232f55 100%);color:#fff;border-radius:3mm;padding:6mm 7mm;margin:4mm 0 3mm;position:relative;overflow:hidden}
.keyband:before{content:"";position:absolute;left:0;right:0;top:0;height:1.4mm;background:linear-gradient(90deg,#49C2B3,#3BACF0,#1966FF,#5E28E5,#8D1CDC,#C93FDB)}
.kh{font-weight:500;font-size:15pt;line-height:1.25;margin-bottom:5mm}
.formula{display:flex;align-items:center;gap:1.6mm;flex-wrap:nowrap}
.term{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.28);border-radius:20px;padding:1.8mm 3mm;font-size:9pt;font-weight:500;white-space:nowrap}
.term.res{background:linear-gradient(90deg,#1966FF,#8D1CDC);border-color:transparent;font-weight:600}
.op{font-size:13pt;font-weight:300;color:#3BACF0}
/* cover */
.cnote{position:absolute;left:18mm;bottom:12mm;font-size:8.5pt;letter-spacing:.06em;color:#B0B5BD}
.cover{color:#fff;padding:0;background:#1A2440;background-size:cover;background-position:center}
.cover .ov{position:absolute;inset:0;background:rgba(26,36,64,.45)}
.clogo{position:absolute;left:18mm;top:18mm}.clogo svg{width:48mm;height:auto}
.cmid{position:absolute;left:18mm;right:18mm;top:105mm}
.ctag{font-size:10pt;letter-spacing:.14em;text-transform:uppercase;color:#49C2B3;font-weight:500;margin-bottom:6mm}
.cover h1{color:#fff;font-size:40pt;font-weight:500;line-height:1.08;margin:0 0 8mm}
.cover p{font-size:15pt;color:#E5E7EB;max-width:150mm;line-height:1.35}
.cbar{position:absolute;left:0;right:0;bottom:0;height:5mm;background:linear-gradient(90deg,#49C2B3,#3BACF0,#1966FF,#5E28E5,#8D1CDC,#C93FDB)}
"""


def font_css():
    face = ""
    for name, w in [("Hairline", 100), ("Light", 300), ("Medium", 500), ("Semibold", 600), ("Bold", 700)]:
        face += (f"@font-face{{font-family:'DTFlow';font-weight:{w};src:url({b64(ASSETS/'fonts'/f'DTFlow-{name}.otf','font/opentype')}) format('opentype')}}\n")
    return face


def svg_inline(name):
    s = (ASSETS / "images" / name).read_text(encoding="utf-8")
    s = re.sub(r"<\?xml.*?\?>", "", s)
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    return s.strip()


def build(lang):
    footer, pages = parse(lang)
    hints = shots_hint()
    assets = {
        "logo_color": svg_inline("dt-logo-color-horizontal.svg"),
        "logo_white": svg_inline("dt-logo-white-horizontal.svg"),
        "bg_cover": b64(ASSETS / "backgrounds" / "title-dark-bg.webp", "image/webp"),
    }
    total = len(pages)
    body = "".join(render_page(p, lang, footer, total, hints, assets) for p in pages)
    doc = f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>Dynatrace Security Guide ({lang})</title><style>{font_css()}{CSS}</style></head><body>{body}</body></html>'
    out_html = OUT / (f"guia-sdr-{lang}.html" if EDITION == "sdr" else f"guia-seguridad-{lang}.html")
    out_html.write_text(doc, encoding="utf-8")
    return out_html


def to_pdf(html_files):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for f in html_files:
            pg = br.new_page()
            pg.goto(f"file://{f}")
            pg.wait_for_timeout(600)
            over = pg.evaluate("""() => [...document.querySelectorAll('.page')].map((p,i)=>{
                const kids=[...p.children]; const foot=p.querySelector('footer');
                const content=p.querySelector('.content'); const shots=p.querySelector('.shots');
                const last=shots||content;
                return foot && last ? [i+1, Math.round(last.getBoundingClientRect().bottom - foot.getBoundingClientRect().top)] : null}).filter(x=>x && x[1]>0)""")
            if over:
                print(f"  ! overlap (px, page): {over}  [{f.name}]")
            pdf = f.with_suffix(".pdf")
            pg.pdf(path=str(pdf), width="210mm", height="297mm", print_background=True,
                   margin={"top": "0", "right": "0", "bottom": "0", "left": "0"})
            print("saved", pdf.name)
            pg.close()
        br.close()


if __name__ == "__main__":
    langs = [a for a in sys.argv[1:] if a in ("es", "en", "pt")] or ["es", "en", "pt"]
    to_pdf([build(l) for l in langs])
