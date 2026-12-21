#!/usr/bin/env python3
"""Generate the Dynatrace Security Score infographic (screenshots/03.<lang>.png)."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

T = {
 "es": dict(title="Cómo se calcula el Dynatrace Security Score", sub="Parte del CVSS y lo ajusta con el contexto real de tu entorno",
   cvss="Severidad base", sig="Señales de tu entorno que puntúan",
   q=["¿Accesible desde una red pública?", "¿Puede alcanzar datos sensibles?", "¿Se usa la función vulnerable?"],
   score="0,1 – 10", res_low="menor riesgo", res_high="riesgo crítico", extra="Contexto adicional",
   pe="no puntúa", kev="catálogo de vulnerabilidades explotadas (CISA)"),
 "en": dict(title="How the Dynatrace Security Score is calculated", sub="It starts from CVSS and adjusts it with the real context of your environment",
   cvss="Base severity", sig="Environment signals that affect the score",
   q=["Reachable from a public network?", "Can it reach sensitive data?", "Is the vulnerable function used?"],
   score="0.1 – 10", res_low="lower risk", res_high="critical risk", extra="Additional context",
   pe="not score relevant", kev="known exploited vulnerabilities catalog (CISA)"),
 "pt": dict(title="Como o Dynatrace Security Score é calculado", sub="Parte do CVSS e o ajusta com o contexto real do seu ambiente",
   cvss="Severidade base", sig="Sinais do seu ambiente que pontuam",
   q=["Acessível a partir de uma rede pública?", "Alcança dados sensíveis?", "A função vulnerável é usada?"],
   score="0,1 – 10", res_low="menor risco", res_high="risco crítico", extra="Contexto adicional",
   pe="não pontua", kev="catálogo de vulnerabilidades exploradas (CISA)"),
}

ICONS = {
 "globe": '<circle cx="24" cy="24" r="15"/><ellipse cx="24" cy="24" rx="6.5" ry="15"/><path d="M9 24h30M11 15h26M11 33h26"/><path d="M36 32l7 12H29z" fill="#fff" stroke="none"/><path d="M36 37v3" stroke="#8D1CDC" stroke-width="2.2"/>',
 "gem": '<path d="M13 9h22l7 10-18 22L6 19z"/><path d="M6 19h36M18 9l-4 10 10 22 10-22-4-10"/>',
 "func": '<path d="M15 14L5 24l10 10M33 14l10 10-10 10"/><path d="M24 14v13" stroke-width="3.4"/><circle cx="24" cy="34" r="1.8" fill="#fff"/>',
 "exploit": '<circle cx="19" cy="29" r="9"/><path d="M26 22l9-9M33 8v4M38 14h4M30 6l1 3"/>',
 "clock": '<circle cx="24" cy="24" r="16"/><path d="M24 14v11l7 4"/>',
}

def icon(name, size=84, bg=True):
    svg = f'<svg viewBox="0 0 48 48" width="{size*0.62:.0f}" height="{size*0.62:.0f}" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'
    return f'<div class="ic" style="width:{size}px;height:{size}px">{svg}</div>'

def font_face():
    out = ""
    for n, w in [("Light", 300), ("Medium", 500), ("Semibold", 600), ("Bold", 700)]:
        b = base64.b64encode((FONTS / f"DTFlow-{n}.otf").read_bytes()).decode()
        out += f"@font-face{{font-family:'DTFlow';font-weight:{w};src:url(data:font/opentype;base64,{b})}}"
    return out

def page(t):
    names = ["Public internet exposure", "Reachable data assets", "Vulnerable functions"]
    cards = "".join(f'<div class="card">{icon(i)}<div><div class="cn">{n}</div><div class="cq">{q}</div></div></div>'
                    for i, n, q in zip(["globe", "gem", "func"], names, t["q"]))
    return f"""<html><head><meta charset="utf-8"><style>{font_face()}
*{{box-sizing:border-box}}body{{margin:0;width:2000px;height:650px;background:#fff;font-family:'DTFlow',Arial,sans-serif;color:#1A2440;position:relative;overflow:hidden}}
.bar{{position:absolute;top:0;left:0;right:0;height:12px;background:linear-gradient(90deg,#49C2B3,#3BACF0,#1966FF,#5E28E5,#8D1CDC,#C93FDB)}}
.wrap{{padding:46px 50px 0}}
h1{{margin:0;font-weight:500;font-size:54px}}.sub{{font-weight:300;font-size:32px;color:#6F747F;margin-top:6px}}
.row{{display:flex;align-items:stretch;gap:18px;margin-top:34px}}
.op{{display:flex;align-items:center;font-size:64px;font-weight:300;color:#1966FF;width:34px;justify-content:center}}
.cvss{{width:290px;border:3px solid #E5E7EB;border-radius:22px;padding:30px;display:flex;flex-direction:column;justify-content:center;background:#F9FAFB}}
.cvss b{{font-size:78px;font-weight:700;color:#1A2440;line-height:1}}.cvss span{{font-size:30px;color:#6F747F;font-weight:300;margin-top:8px}}
.mid{{flex:1}}.sig{{font-size:28px;font-weight:600;color:#1966FF;letter-spacing:.04em;text-transform:uppercase;margin-bottom:12px}}
.cards{{display:flex;gap:18px}}.card{{flex:1;border:3px solid #1966FF;border-radius:22px;padding:24px 22px;display:flex;gap:20px;align-items:center;background:#EEF3FF;min-height:178px}}
.ic{{flex:0 0 auto;border-radius:50%;background:linear-gradient(135deg,#1966FF,#8D1CDC);display:flex;align-items:center;justify-content:center}}
.cn{{font-size:33px;font-weight:600;line-height:1.1}}.cq{{font-size:29px;font-weight:300;margin-top:8px;line-height:1.2}}
.res{{width:360px;border-radius:22px;padding:28px 30px;color:#fff;background:linear-gradient(135deg,#1A2440,#232f55);display:flex;flex-direction:column;justify-content:center;position:relative;overflow:hidden}}
.res:before{{content:"";position:absolute;left:0;right:0;top:0;height:8px;background:linear-gradient(90deg,#49C2B3,#3BACF0,#1966FF,#5E28E5,#8D1CDC,#C93FDB)}}
.res b{{font-size:38px;font-weight:600;line-height:1.1}}.res .n{{font-size:60px;font-weight:700;margin:8px 0}}
.scale{{height:16px;border-radius:8px;background:linear-gradient(90deg,#49C2B3,#1966FF,#8D1CDC,#C93FDB)}}
.lab{{display:flex;justify-content:space-between;font-size:24px;color:#B0B5BD;margin-top:8px}}
.extra{{display:flex;align-items:center;gap:26px;margin-top:30px}}.extra .l{{font-size:26px;font-weight:600;color:#6F747F;letter-spacing:.04em;text-transform:uppercase}}
.chip{{display:flex;align-items:center;gap:16px;border:3px solid #E5E7EB;border-radius:60px;padding:10px 30px 10px 12px;font-size:28px;background:#fff}}
.chip .ic{{background:#6F747F}}.chip b{{font-weight:600}}.chip span{{color:#6F747F;font-weight:300}}
</style></head><body><div class="bar"></div><div class="wrap">
<h1>{t['title']}</h1><div class="sub">{t['sub']}</div>
<div class="row">
 <div class="cvss"><b>CVSS</b><span>{t['cvss']}</span></div><div class="op">+</div>
 <div class="mid"><div class="sig">{t['sig']}</div><div class="cards">{cards}</div></div>
 <div class="op">=</div>
 <div class="res"><b>Dynatrace<br>Security Score</b><div class="n">{t['score']}</div><div class="scale"></div><div class="lab"><span>{t['res_low']}</span><span>{t['res_high']}</span></div></div>
</div>
<div class="extra"><div class="l">{t['extra']}</div>
 <div class="chip">{icon('exploit',60)}<div><b>Public exploit</b> <span>· {t['pe']}</span></div></div>
 <div class="chip">{icon('clock',60)}<div><b>In CISA KEV</b> <span>· {t['kev']}</span></div></div>
</div></div></body></html>"""

if __name__ == "__main__":
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for lang, t in T.items():
            pg = br.new_page(viewport={"width": 2000, "height": 650})
            pg.set_content(page(t))
            pg.wait_for_timeout(300)
            out = ROOT / "screenshots" / f"03.{lang}.png"
            pg.screenshot(path=str(out))
            print("saved", out.name)
        br.close()
