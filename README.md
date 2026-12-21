# Guía de seguridad con Dynatrace (ES · EN · PT)

Guía PDF de 12 páginas para clientes técnicos: cómo usar Dynatrace para detectar vulnerabilidades (RVA), bloquear ataques (RAP), revisar la postura de Kubernetes (Security Posture Management / KSPM) y analizar riesgos con Dynatrace Assist. Tema claro, formato Dynatrace Corporate 2026 y disclaimers de consumo DPS y de «documento no oficial» en cada página.

> **Documento informativo no oficial.** No es una publicación de Dynatrace. El repositorio incluye fuentes, logos y fondos de marca: mantenerlo **privado**.

## Resultado
`build/guia-seguridad-es.pdf`, `build/guia-seguridad-en.pdf`, `build/guia-seguridad-pt.pdf`

| Pág. | Contenido |
|------|-----------|
| 1 | Portada |
| 2 | Qué es vulnerable, qué se ataca y qué está mal configurado (4 capas) |
| 3 | Requisitos, Assist agentic y cómo se factura |
| 4–5 | Vulnerabilidades: activación y priorización (Dynatrace Security Score) |
| 6–7 | Ataques: activación (RAP) e investigación (Threats & Exploits) |
| 8 | Posture: Security Posture Management (KSPM) |
| 9–10 | Dynatrace Assist: prompts y ejemplos |
| 11 | Del finding a la acción: Workflows, Notebooks, Dashboards y plan de 30 días |
| 12 | Más información |

## Edición SDR (captación)
Versión corta de 6 páginas, centrada en valor y sin pasos de configuración, pensada para compartir con prospects o en redes. Usa solo capturas sin IPs ni hostnames (`screenshots/sdr/`) y un pie de página reducido.

`build/guia-sdr-es.pdf`, `build/guia-sdr-en.pdf`, `build/guia-sdr-pt.pdf`

```bash
python3 build/assist_cards.py       # tarjetas de preguntas de Assist (screenshots/sdr/05.<lang>.png)
python3 build/build.py sdr          # edición SDR, los tres idiomas
```
Contenido en `content/sdr/<idioma>.md`; textos de apoyo (post de LinkedIn y mensaje corto) en `content/sdr/social-copy.md`. Antes de publicar en redes, validar con marketing.

## Estructura
```
content/            Contenido por idioma (content/sdr/ = edición SDR) (es.md, en.md, pt.md) + índice de capturas y lista de verificación
screenshots/        Capturas recortadas que se incrustan (originals/ = sin recortar)
assets/             Fuentes DTFlow, logos y fondos (de la skill dt-slides)
build/build.py      Genera HTML y PDF de los 3 idiomas
build/assist_cards.py Genera las tarjetas de preguntas de Assist (edición SDR)
build/infographic.py Genera la infografía del Dynatrace Security Score (screenshots/03.<lang>.png)
```

## Cómo construir
Requisitos: Python 3.10+, `playwright` (con Chromium) y `pillow` (solo para recortar capturas).

```bash
pip install playwright pillow
playwright install chromium

python3 build/infographic.py        # solo si cambia la infografía 03
python3 build/build.py              # los tres idiomas
python3 build/build.py es           # solo uno
```
Los HTML intermedios (`build/*.html`) no se versionan.

## Cómo editar
- **Texto:** `content/<idioma>.md`. Cada página empieza con `## P<n> · nombre`; los campos son `**Etiqueta:** valor`. Los cambios se aplican siempre en los tres idiomas.
- **Capturas:** `screenshots/NN.png`. Una captura por idioma (`NN.<lang>.png`) tiene prioridad. La 12 usa `12-1-<lang>.png` y `12-2-<lang>.png`. En el texto, `` `[CAPTURA NN]` `` / `` `[SCREENSHOT NN]` `` marca dónde va cada una; sin imagen se dibuja un placeholder.
- **Páginas con imagen a tamaño natural:** 6, 7, 8, 10 y 11 (`nat` en `build.py`). Si añades texto, recorta la imagen para que el pie legal siga visible; tras cada cambio revisa que la última línea del pie no quede cortada.

## Criterios de redacción
- Nombres de apps y de la UI tal como salen en la plataforma (*Settings*, *affected entities*, *Block*…), también en ES y PT.
- Conceptos generales en el idioma del documento (inyección SQL, falsos positivos, remediación). «Librerías» en ES y «bibliotecas» en PT.
- Dynatrace Security Score (DSS), no «Davis».
- Colores de las cajas: rosa = consumo, azul verdoso = información, azul = buena práctica, morado = mensaje clave.

## Antes de distribuir
Ver `content/verificar-en-tenant.md` (puntos pendientes de verificar y nota sobre datos de las capturas).
