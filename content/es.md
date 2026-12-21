# ES · Guía de seguridad con Dynatrace (12 páginas)

> Convención: `[CAPTURA NN]` = captura que aportarás (ver `screenshots-needed.md`). `{DPS}` = pie fijo con el disclaimer de consumo en todas las páginas.

## Footer fijo {DPS}
Las capacidades de Dynatrace descritas en esta guía (seguridad, Dynatrace Assist, consultas DQL y automatización) se facturan por consumo con Dynatrace Platform Subscription (DPS). Activarlas o usarlas puede generar consumo adicional. Consulta tu contrato y los dashboards de uso de DPS, o a tu equipo de cuenta, antes de activarlas a gran escala.

**Documento informativo no oficial:** no es una publicación oficial de Dynatrace ni constituye asesoramiento, garantía o compromiso contractual. Funcionalidades, nombres y condiciones de consumo pueden cambiar: consulta la documentación oficial y tu contrato. Contenido ofrecido «tal cual»; su autor no asume responsabilidad derivada de su uso.

---

## P1 · Portada
**Título:** Protege tu negocio con Dynatrace
**Subtítulo:** Guía práctica para detectar vulnerabilidades, bloquear ataques, mejorar tu postura de seguridad y analizar tus datos con Dynatrace Assist
**Aviso:** Documento informativo no oficial

---

## P2 · Por qué ahora
**Titular:** Qué es vulnerable, qué se ataca y qué está mal configurado
**Texto:** Las aplicaciones modernas dependen de cientos de librerías de terceros, containers y servicios cloud. Cada una amplía la superficie de ataque, y los atacantes explotan vulnerabilidades en cuestión de días. Dynatrace ya ve tu entorno en tiempo de ejecución: puede decirte qué es vulnerable, qué está siendo atacado y qué está mal configurado.

**Las 4 capas:**
1. **Vulnerabilidades** — ¿Qué librerías y runtimes vulnerables tengo en producción? → app *Vulnerabilities*
2. **Ataques** — ¿Alguien está intentando explotarlas ahora? → app *Threats & Exploits*
3. **Posture** — ¿Mi Kubernetes y mi configuración cumplen las buenas prácticas? → app *Security Posture Management*
4. **Logs, trazas y análisis con IA** — Busca otras señales de ataque y pregunta en lenguaje natural → *Dynatrace Assist*, *Notebooks*, *Workflows*

**Mensaje clave:** Seguridad desde los datos que ya tienes en la plataforma
**Fórmula:** Vulnerabilidades + Ataques + Posture + Logs y trazas = Riesgo con contexto

---

## P3 · Antes de empezar
**Titular:** Requisitos y consumo
**Checklist:**
- ☐ OneAgent instalado en los hosts / Dynatrace Operator en Kubernetes
- ☐ Permisos para modificar *Settings* y acceso a las apps de seguridad
- ☐ Para KSPM (parte de Security Posture Management): Dynatrace Operator 1.5.0 o superior (recomendado Node Configuration Collector)
- ☐ Decide el scope inicial: un host group / cluster piloto antes de activar en todo el entorno
- ☐ Prevé un reinicio de los procesos monitorizados: la detección code-level y RAP se aplican tras reiniciarlos

**Para usar Dynatrace Assist en modo agentic:**
- ☐ *Settings* → *Dynatrace Intelligence* → *Generative and agentic AI*: activa *Enable generative AI* y *Enable agentic AI* (para ver la página necesitas las policies Setting Reader y Setting Writer)
- ☐ Permisos de usuario para Assist, por ejemplo `ai:operator:execute`, `mcp-gateway:servers:invoke`, `davis-copilot:conversations:execute` y `davis-copilot:dql2nl:execute`, además de lectura sobre los datos de Grail que quieras consultar
- ☐ Decide qué buckets o tablas puede consultar Assist (las consultas con contexto del entorno son opt-in y admiten exclusiones)

**Cómo se factura:**
| Capacidad | Unidad de consumo (DPS) |
|---|---|
| Runtime Vulnerability Analytics (RVA) | GiB-hora de memoria de los hosts monitorizados |
| Runtime Application Protection (RAP) | GiB-hora de memoria de los hosts monitorizados |
| Security Posture Management (incluye KSPM) | Host-hora |
| Dynatrace Assist en la UI (chat, Notebooks, Dashboards) | Sin licencia aparte; las consultas DQL que ejecuta consumen según los datos escaneados |
| Uso agentic fuera de la UI (acciones de IA en Workflows, API, MCP) | AI Units, más las consultas que se ejecuten |
**Disclaimer destacado:** Estas capacidades, y el uso agentic de Assist fuera de la UI, generan consumo DPS. Empieza por un scope acotado, mide el consumo y amplía. Puedes verlo en *Account Management → Subscription* y en el dashboard «Usage – Application Security».

---

## P4 · Vulnerabilidades (1/2): actívalo
**App:** Vulnerabilities · **Capacidad:** Runtime Vulnerability Analytics (RVA)
**Titular:** Descubre qué librerías vulnerables hay realmente en ejecución
**Pasos:**
1. Abre *Settings* → *Analyze and alert* → *Application security* → *Vulnerability analytics*. `[CAPTURA 01]`
2. Activa la detección a nivel de entorno, o limítala por host group / Kubernetes namespace para empezar.
3. Espera unos minutos y abre la app **Vulnerabilities**. `[CAPTURA 02]`

**Qué obtienes:**
- **Visibilidad completa:** vulnerabilidades en librerías de terceros, runtimes y código propio (third-party y code-level), siempre ligadas a las affected entities: procesos, servicios, hosts y pods.
- **Contexto de riesgo:** exposición a internet, datos sensibles alcanzables y si la función vulnerable se usa realmente en runtime, para saber cuáles importan de verdad.
- **Seguimiento hasta el cierre:** estado, evolución e intentos de explotación de cada vulnerabilidad, para saber quién debe actuar y si ya está resuelta.

---

## P5 · Vulnerabilidades (2/2): prioriza
**Titular:** De 1.000 CVE a los 10 que importan
**Dynatrace Security Score (DSS):** parte del CVSS y lo ajusta según exposición a internet y datos sensibles alcanzables, y si la función vulnerable se usa en runtime. Escala 0,1 – 10.
**Cómo usarlo:**
- Ordena por *Dynatrace Security Score* y filtra por *Critical*/*High*. `[CAPTURA 03]`
- Abre el detalle: las señales que puntúan (exposición a internet, datos alcanzables, funciones vulnerables en uso), el estado y la remediación. `[CAPTURA 04]`
- Usa *Security Advisor* para resolver primero lo que más reduce el riesgo: una sola actualización puede cerrar varias vulnerabilidades críticas. `[CAPTURA 05]`
**Callout:** Dynatrace identifica y monitoriza; la corrección la aplica tu equipo (actualizar librería, parchear).

---

## P6 · Ataques (1/2): actívalo
**App:** Threats & Exploits · **Capacidad:** Runtime Application Protection (RAP)
**Titular:** Detecta y bloquea ataques contra tus aplicaciones
**Pasos:**
1. Abre *Settings* → *Analyze and alert* → *Application security* → *Application protection*. `[CAPTURA 06]`
2. Activa *Runtime Application Protection* y reinicia los procesos para que se aplique. Las reglas por defecto empiezan en modo **Monitor**: solo detectan los ataques entrantes.
3. Cuando hayas validado que no hay falsos positivos, pasa a **Block** para detener los ataques. Usa las *Allowlist rules* para excluir tráfico legítimo.
**Qué detecta:** inyección SQL, inyección de comandos, SSRF, JNDI injection (p. ej. Log4Shell), entre otros.
**Qué obtienes:**
- **Detección en runtime:** ataques contra tus aplicaciones detectados mientras ocurren, no a posteriori.
- **Control gradual:** empieza en Monitor y pasa a Block de forma controlada, por tecnología o process group.
- **Contexto:** cada ataque se vincula a las affected entities y a las vulnerabilidades relacionadas.

---

## P7 · Ataques (2/2): investiga
**Titular:** Mira quién intenta explotar tus vulnerabilidades, en tiempo real
**Cómo investigarlo:**
1. Abre **Threats & Exploits** y revisa los detection findings por severidad, tipo (SSRF, inyección SQL…) y momento. `[CAPTURA 07]`
2. Abre un finding: el actor (IP) y su prevalencia, el affected object y las related entities (procesos, hosts, containers, clusters). `[CAPTURA 08]`
3. Usa *Explain finding* para obtener una explicación en lenguaje natural.

---

## P8 · Posture: Security Posture Management
**App:** Security Posture Management · **Incluye:** Kubernetes Security Posture Management (KSPM)
**Titular:** Configuración segura en tus clusters, de forma continua
**Pasos:**
1. Configura KSPM en tu `DynaKube` (Operator ≥ 1.5.0). Desde la 1.9.0 se habilita automáticamente la primera vez que se despliega un DynaKube con KSPM configurado.
2. Si no se activó automáticamente, abre *Settings* → *Analyze and alert* → *Application security* → *Kubernetes Security Posture Management* y activa *Enable Security Posture Management* (para el entorno o por cluster).
3. Abre **Security Posture Management**: cumplimiento por estándar (Security Essentials, CIS, DISA STIG, DORA, NIST) y por severidad. `[CAPTURA 10]`
4. En *Assessment results*, abre una regla fallida: recursos evaluados, propiedades de configuración relevantes y *Explain assessment*. `[CAPTURA 11]`
**Qué detecta:** malas configuraciones, hardening y posibles incumplimientos de benchmarks reconocidos.
**Nota:** cobertura por cluster de hasta 100 nodos y 3.000 pods.

---

## P9 · Dynatrace Assist (1/2): pregunta
**Titular:** Pregunta a Assist por tus señales de seguridad
**Texto:** Usa **Dynatrace Assist** para consultar en lenguaje natural lo que ven *Vulnerabilities*, *Threats & Exploits* y *Security Posture Management*, y también tus logs, trazas y métricas en Grail. Genera y explica la consulta DQL para que la verifiques y la guardes en un *Notebook* o *Dashboard*.
| Quiero saber… | Pregúntale a Assist |
|---|---|
| § Señales de las apps de seguridad | |
| Qué es urgente | «¿Qué vulnerabilidades críticas están expuestas a internet y tienen funciones vulnerables en uso?» |
| Qué librerías | «¿Qué librerías vulnerables afectan a mis servicios de producción?» |
| Qué ataques hay | «Muéstrame los ataques detectados en las últimas 24 horas por tipo y servicio» |
| Posture K8s | «¿Qué clusters incumplen reglas de severidad alta y por qué?» |
| Resumen | «Resume mi postura de seguridad de esta semana» |
| § Logs y trazas: otros vectores de ataque | |
| Picos de tráfico (DoS, scraping, credential stuffing) | «¿Ha habido picos anómalos de peticiones al servicio de login en las últimas 24 horas? ¿Desde qué IPs?» |
| Escaneo de endpoints | «Muéstrame los endpoints con más respuestas 404 en la última hora y las IPs que los consultan» |
| Fuerza bruta | «¿Qué IPs acumulan más respuestas 401 o 403 contra el mismo endpoint?» |
| Datos sensibles en logs | «Busca en los logs patrones de tarjetas de crédito, tokens, contraseñas o API keys» |
| Intentos de inyección | «¿Hay requests con patrones de inyección SQL o path traversal en las URLs o parámetros?» |
| Indicadores de compromiso (IoC) | «¿Alguna de estas IPs o dominios aparece en mis logs o trazas?» |
**Flujo recomendado:** Pregunta → revisa la consulta DQL y valida el resultado → guárdala en un Notebook → automatiza el aviso con un Workflow
**Nota:** las consultas DQL sobre logs y trazas consumen DPS según el volumen de datos escaneado (salvo las consultas incluidas en buckets de logs con *Retain with Included Queries*). Acota el rango de tiempo y filtra pronto para reducirlo.

---

## P10 · Dynatrace Assist (2/2): ejemplos
**Titular:** De la pregunta a la respuesta, con la consulta a la vista
**Texto:** Assist responde con un resumen, las entidades afectadas y la consulta DQL ejecutada, para que puedas verificar el resultado antes de actuar. Son dos conversaciones distintas, como ejemplos independientes.
**Qué observar:**
- **Contexto de seguridad:** a la izquierda, vulnerabilidades críticas expuestas a internet con funciones vulnerables en uso, y los procesos y workloads afectados.
- **Consulta visible:** el paso *Run query* permite revisar el DQL antes de fiarte del resultado.
- **Logs y trazas:** a la derecha, otra conversación distinta detecta picos anómalos de peticiones a rutas de login y las IPs de origen. `[CAPTURA 12]`

---

## P11 · Del finding a la acción
**Titular:** Automatiza la respuesta y mide el progreso
**Piezas de la plataforma:**
- **Workflows** — automatiza avisos y acciones ante un problema o un hallazgo de seguridad. Por ejemplo, la plantilla *Security Association Agent* cruza los problemas de Davis con los hallazgos de seguridad de las entidades afectadas y avisa por Slack y email según un umbral de score (usa IA generativa, por lo que consume AI Units). `[CAPTURA 13]`
- **Notebooks** — investiga con DQL sobre security events.
- **Dashboards** — el dashboard *Vulnerability risk exposure* (Ready-made) resume vulnerabilidades, procesos y paquetes afectados, filtrable por host, cluster y namespace. `[CAPTURA 14]`
**Plan de 30 días:**
| Semana | Objetivo |
|---|---|
| 1 | Activar RVA en un scope piloto y revisar el consumo DPS |
| 2 | Activar RAP en modo Monitor y Security Posture Management (KSPM) en un cluster |
| 3 | Crear Workflows de aviso y un Dashboard de seguridad |
| 4 | Pasar RAP a Block donde proceda, ampliar el scope y definir KPIs (p. ej. tiempo de remediación) |

---

## P12 · Más información
**Titular:** Seguridad con contexto, en la misma plataforma
**Por qué Dynatrace:**
1. **Una sola plataforma** — Observabilidad y seguridad comparten datos, topología y contexto: sin silos ni herramientas que correlacionar a mano.
2. **Prioridad por riesgo real** — Dynatrace Security Score combina la severidad con la exposición y el uso en runtime de cada vulnerabilidad.
3. **De la detección a la acción** — Dynatrace Assist, Notebooks y Workflows convierten un finding en una respuesta, sin salir de la plataforma.
**Dónde seguir aprendiendo:**
| Recurso | Dónde encontrarlo |
|---|---|
| Documentación de seguridad | docs.dynatrace.com/docs/secure |
| Blog de Dynatrace | dynatrace.com/news/blog |
| Dynatrace Community | community.dynatrace.com |
| Dynatrace University | university.dynatrace.com |
| Prueba Dynatrace en un entorno de demostración | dynatrace.com/signup |
