# ES · Guía de seguridad con Dynatrace, edición SDR (6 páginas)

## Footer fijo {DPS}
Las capacidades descritas se facturan por consumo con Dynatrace Platform Subscription (DPS); consulta con tu equipo de cuenta antes de activarlas a gran escala.

**Documento informativo no oficial:** no constituye asesoramiento, garantía ni compromiso contractual; funcionalidades y condiciones pueden cambiar. Consulta la documentación oficial de Dynatrace.

---

## P1 · Portada
**Título:** Protege tu negocio con Dynatrace
**Subtítulo:** Cómo usar los datos que Dynatrace ya tiene de tu entorno para saber qué es vulnerable, qué se está atacando y qué está mal configurado
**Aviso:** Documento informativo no oficial

---

## P2 · Por qué ahora
**Titular:** Demasiadas alertas, poca claridad
**Texto:** Tus aplicaciones dependen de cientos de librerías de terceros, containers y servicios cloud. Cada una amplía la superficie de ataque, y los atacantes explotan vulnerabilidades en cuestión de días. Dynatrace ya ve tu entorno en tiempo de ejecución, así que puede decirte qué es vulnerable, qué está siendo atacado y qué está mal configurado.

**Las 4 capas:**
1. **Vulnerabilidades** — ¿Qué librerías y runtimes vulnerables tengo en producción? → app *Vulnerabilities*
2. **Ataques** — ¿Alguien está intentando explotarlas ahora? → app *Threats & Exploits*
3. **Posture** — ¿Mi Kubernetes cumple las buenas prácticas? → app *Security Posture Management*
4. **Logs, trazas e IA** — Busca otras señales de ataque y pregunta en lenguaje natural → *Dynatrace Assist*

**Mensaje clave:** Seguridad desde los datos que ya tienes en la plataforma
**Fórmula:** Vulnerabilidades + Ataques + Posture + Logs y trazas = Riesgo con contexto

---

## P3 · Prioriza
**Titular:** De 1.000 CVE a los 10 que importan
**Texto:** Dynatrace Security Score parte del CVSS y lo ajusta con lo que ocurre en tu entorno: si la vulnerabilidad es accesible desde internet, si puede alcanzar datos sensibles y si la función vulnerable se usa de verdad.
**Qué consigues:**
- **Menos ruido:** tu equipo empieza por lo que realmente puede explotarse en tu entorno, no por lo que solo parece grave en el papel. `[CAPTURA 01]`
- **Cada vulnerabilidad, con contexto:** procesos, servicios, hosts y pods afectados, además del estado y su evolución. `[CAPTURA 02]`
- **Arreglos con más impacto:** *Security Advisor* indica qué actualización cierra más vulnerabilidades críticas a la vez.
**Callout:** Dynatrace identifica y prioriza; la corrección la aplica tu equipo.

---

## P4 · Ataques y postura
**Titular:** Ve qué se está atacando y qué está mal configurado
**Ataques en tiempo real:**
- **Detección en runtime:** inyección SQL, inyección de comandos, SSRF o JNDI detectados mientras ocurren, no a posteriori. `[CAPTURA 03]`
- **Control gradual:** empieza en modo Monitor y pasa a Block cuando lo hayas validado.
- **Contexto:** cada ataque se vincula a las entidades afectadas y a las vulnerabilidades relacionadas.
**Configuración segura en Kubernetes:**
- **Revisión continua:** tus clusters frente a benchmarks reconocidos (CIS, DISA STIG, NIST, DORA). `[CAPTURA 04]`
- **Prioridad clara:** por severidad y recurso afectado, con una explicación de cómo corregirlo.

---

## P5 · Pregunta y actúa
**Titular:** Pregunta a tus datos y automatiza la respuesta
**Texto:** Con **Dynatrace Assist** puedes consultar en lenguaje natural lo que ven las apps de seguridad y también tus logs, trazas y métricas. Genera y explica la consulta DQL para que la verifiques antes de actuar.
**Para qué sirve:**
- **Investigar más rápido:** picos de tráfico, escaneos de endpoints, fuerza bruta, datos sensibles en logs o indicadores de compromiso, sin escribir la consulta a mano. `[CAPTURA 05]` `[CAPTURA 12]`
- **Pasar del hallazgo a la acción:** guarda la consulta en un *Notebook* y automatiza los avisos con un *Workflow*, que ejecuta la consulta y notifica por Slack o email.
**Mensaje clave:** De la pregunta al aviso, con Workflows
**Fórmula:** Pregunta + Consulta DQL + Workflow = Aviso automático

---

## P6 · Siguiente paso
**Titular:** Seguridad con contexto, en la misma plataforma
**Por qué Dynatrace:**
1. **Una sola plataforma** — Observabilidad y seguridad comparten datos, topología y contexto: sin silos ni herramientas que correlacionar a mano.
2. **Prioridad por riesgo real** — Dynatrace Security Score combina la severidad con la exposición y el uso en runtime de cada vulnerabilidad.
3. **De la detección a la acción** — Dynatrace Assist, Notebooks y Workflows convierten un hallazgo en una respuesta, sin salir de la plataforma.
**Da el siguiente paso:**
| Quiero… | Dónde |
|---|---|
| Probar Dynatrace en un entorno de demostración | dynatrace.com/signup |
| Hablar con un especialista | dynatrace.com/contact |
| Conocer la plataforma de seguridad | dynatrace.com/platform/application-security |
| Leer la documentación | docs.dynatrace.com/docs/secure |
