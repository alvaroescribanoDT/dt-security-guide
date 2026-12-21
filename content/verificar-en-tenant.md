# A verificar antes de enviar a clientes

Contenido escrito a partir de la documentación pública (docs.dynatrace.com) y de capturas de un tenant de demo. Puntos que conviene confirmar:

| # | Tema | Estado |
|---|------|--------|
| 1 | Rutas de Settings de RVA, RAP y Security Posture Management | Contrastadas con docs y capturas (RVA, RAP, SPM) |
| 2 | Unidades de consumo: RVA/RAP en GiB-hora de memoria de host, SPM en host-hora | Pendiente: confirmar con el rate card vigente |
| 3 | Nombre del dashboard «Usage – Application Security» (P3) | Pendiente |
| 4 | KSPM: Operator ≥ 1.5.0, auto-habilitación desde 1.9.0 | Contrastado con docs |
| 5 | Prompts de Assist (P9): probar y conservar solo los que respondan bien | Pendiente |
| 6 | Tipos de ataque que detecta RAP (SQLi, command injection, SSRF, JNDI) | Pendiente |
| 7 | Límites KSPM: 100 nodos / 3.000 pods por cluster | Contrastado con docs |
| 8 | Consumo de consultas DQL sobre logs y trazas (por GiB escaneado); la doc de licenciamiento de OTel es incoherente (Traces vs Logs) | Pendiente |
| 9 | Assist en la UI sin licencia aparte; API, MCP y acciones de IA en Workflows con AI Units | Pendiente: versión mínima y rate card |
| 10 | Assist agentic: Settings → Dynatrace Intelligence → Generative and agentic AI, policies Setting Reader/Writer y permisos mínimos citados en la P3 | Pendiente en tenant |
| 11 | Reinicio de procesos tras activar code-level y RAP (P3, P6) | Contrastado con docs |
| 12 | Deep monitoring requerido por RVA/RAP según docs: confirmar el requisito de OneAgent (¿Full-Stack?) | Pendiente |
| 13 | La plantilla *Security Association Agent* y el dashboard *Vulnerability risk exposure* están disponibles en cualquier tenant y versión | Pendiente |
| 14 | Uso del logo y la tipografía de Dynatrace en un documento «no oficial» | Pendiente: marketing/legal |

## Datos de las capturas
Todas proceden de un tenant de demo (aplicación *unguard*). Contienen IPs privadas, hostnames internos (`*.ec2.internal`, `eks-live`) e IPs públicas de escáneres. Revisar antes de distribuir fuera de la compañía.

## Módulos posibles fuera de alcance
| Módulo | Cuándo incluirlo |
|---|---|
| Compliance Assistant (DORA) | Clientes financieros/UE |
| Búsqueda de IoC con DQL en logs y trazas | Clientes con incidente reciente o SOC |
| Cloud posture (AWS/Azure/GCP) | Clientes multicloud; verificar disponibilidad |
