#!/usr/bin/env python3
"""Generate the 'questions you can ask Dynatrace Assist' card image for the SDR edition
(screenshots/sdr/05.<lang>.png). Illustrative prompts only: no customer or tenant data."""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "assets" / "fonts"

# (category key, question)
T = {
 "es": dict(cat={"vul": "Vulnerabilidades", "att": "Ataques", "pos": "Posture", "log": "Logs", "ioc": "Indicadores de compromiso"},
   q=[("vul", "¿Qué vulnerabilidades críticas están expuestas a internet y tienen funciones vulnerables en uso?"),
      ("att", "Muéstrame los ataques detectados en las últimas 24 horas por tipo y servicio"),
      ("pos", "¿Qué clusters incumplen reglas de severidad alta y por qué?"),
      ("log", "¿Ha habido picos anómalos de peticiones al login? ¿Desde qué IPs?"),
      ("log", "Busca en los logs patrones de tarjetas de crédito, tokens o API keys"),
      ("ioc", "¿Alguna de estas IPs o dominios aparece en mis logs o trazas?")]),
 "en": dict(cat={"vul": "Vulnerabilities", "att": "Attacks", "pos": "Posture", "log": "Logs", "ioc": "Indicators of compromise"},
   q=[("vul", "Which critical vulnerabilities are internet-exposed and have vulnerable functions in use?"),
      ("att", "Show me attacks detected in the last 24 hours by type and service"),
      ("pos", "Which clusters fail high-severity rules and why?"),
      ("log", "Were there anomalous request spikes on login? From which IPs?"),
      ("log", "Search the logs for credit card patterns, tokens or API keys"),
      ("ioc", "Do any of these IPs or domains appear in my logs or traces?")]),
 "pt": dict(cat={"vul": "Vulnerabilidades", "att": "Ataques", "pos": "Posture", "log": "Logs", "ioc": "Indicadores de comprometimento"},
   q=[("vul", "Quais vulnerabilidades críticas estão expostas à internet e têm funções vulneráveis em uso?"),
      ("att", "Mostre os ataques detectados nas últimas 24 horas por tipo e serviço"),
      ("pos", "Quais clusters descumprem regras de severidade alta e por quê?"),
      ("log", "Houve picos anômalos de requests no login? De quais IPs?"),
      ("log", "Busque nos logs padrões de cartão de crédito, tokens ou API keys"),
      ("ioc", "Algum destes IPs ou domínios aparece nos meus logs ou traces?")]),
}
COLOR = {"vul": "#1966FF", "att": "#5E28E5", "pos": "#49C2B3", "log": "#8D1CDC", "ioc": "#C93FDB"}


def font_face():
    out = ""
    for n, w in [("Light", 300), ("Medium", 500), ("Semibold", 600), ("Bold", 700)]:
        b = base64.b64encode((FONTS / f"DTFlow-{n}.otf").read_bytes()).decode()
        out += f"@font-face{{font-family:'DTFlow';font-weight:{w};src:url(data:font/opentype;base64,{b})}}"
    return out


def page(t):
    cards = ""
    for k, q in t["q"]:
        c = COLOR[k]
        cards += (f'<div class="card" style="border-top-color:{c}"><div class="cat" style="color:{c}">{t["cat"][k]}</div>'
                  f'<div class="q">“{q}”</div></div>')
    return f"""<html><head><meta charset="utf-8"><style>{font_face()}
*{{box-sizing:border-box}}body{{margin:0;width:2000px;height:680px;background:#fff;font-family:'DTFlow',Arial,sans-serif;color:#1A2440;overflow:hidden}}
.grid{{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;padding:10px 10px}}
.card{{border:3px solid #E5E7EB;border-top:12px solid #1966FF;border-radius:22px;padding:30px 34px 34px;background:#F9FAFB;min-height:262px}}
.cat{{font-size:28px;font-weight:600;letter-spacing:.05em;text-transform:uppercase;margin-bottom:18px}}
.q{{font-size:41px;font-weight:300;line-height:1.28}}
</style></head><body><div class="grid">{cards}</div></body></html>"""


if __name__ == "__main__":
    out_dir = ROOT / "screenshots" / "sdr"
    out_dir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for lang, t in T.items():
            pg = br.new_page(viewport={"width": 2000, "height": 680})
            pg.set_content(page(t))
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(out_dir / f"05.{lang}.png"))
            print("saved", f"05.{lang}.png")
        br.close()
