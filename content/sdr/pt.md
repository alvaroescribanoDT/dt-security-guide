# PT · Guia de segurança com Dynatrace, edição SDR (6 páginas)

## Rodapé fixo {DPS}
As capacidades descritas são cobradas por consumo no Dynatrace Platform Subscription (DPS); consulte sua equipe de conta antes de ativá-las em larga escala.

**Documento informativo não oficial:** não constitui aconselhamento, garantia nem compromisso contratual; funcionalidades e condições podem mudar. Consulte a documentação oficial da Dynatrace.

---

## P1 · Capa
**Título:** Proteja o seu negócio com a Dynatrace
**Subtítulo:** Como usar os dados que a Dynatrace já tem do seu ambiente para saber o que é vulnerável, o que está sendo atacado e o que está mal configurado
**Aviso:** Documento informativo não oficial

---

## P2 · Por que agora
**Título:** Alertas demais, clareza de menos
**Texto:** Suas aplicações dependem de centenas de bibliotecas de terceiros, containers e serviços em nuvem. Cada um amplia a superfície de ataque, e os atacantes exploram vulnerabilidades em poucos dias. A Dynatrace já enxerga o seu ambiente em tempo de execução, então pode dizer o que é vulnerável, o que está sendo atacado e o que está mal configurado.

**As 4 camadas:**
1. **Vulnerabilidades** — Quais bibliotecas e runtimes vulneráveis tenho em produção? → app *Vulnerabilities*
2. **Ataques** — Alguém está tentando explorá-las agora? → app *Threats & Exploits*
3. **Posture** — Meu Kubernetes segue as boas práticas? → app *Security Posture Management*
4. **Logs, traces e IA** — Busque outros sinais de ataque e pergunte em linguagem natural → *Dynatrace Assist*

**Mensagem-chave:** Segurança a partir dos dados que você já tem na plataforma
**Fórmula:** Vulnerabilidades + Ataques + Posture + Logs e traces = Risco com contexto

---

## P3 · Priorize
**Título:** De 1.000 CVEs para os 10 que importam
**Texto:** O Dynatrace Security Score parte do CVSS e o ajusta com o que acontece no seu ambiente: se a vulnerabilidade é acessível pela internet, se pode alcançar dados sensíveis e se a função vulnerável é realmente usada.
**O que você obtém:**
- **Menos ruído:** sua equipe começa pelo que realmente pode ser explorado no seu ambiente, não pelo que só parece grave no papel. `[CAPTURA 01]`
- **Cada vulnerabilidade, com contexto:** processos, serviços, hosts e pods afetados, além do status e da evolução. `[CAPTURA 02]`
- **Correções de maior impacto:** o *Security Advisor* indica qual atualização fecha mais vulnerabilidades críticas de uma só vez.
**Destaque:** A Dynatrace identifica e prioriza; a correção é aplicada pela sua equipe.

---

## P4 · Ataques e postura
**Título:** Veja o que está sendo atacado e o que está mal configurado
**Ataques em tempo real:**
- **Detecção em runtime:** injeção de SQL, injeção de comandos, SSRF ou JNDI detectados enquanto acontecem, não depois. `[CAPTURA 03]`
- **Controle gradual:** comece no modo Monitor e passe para Block depois de validar.
- **Contexto:** cada ataque é ligado às entidades afetadas e às vulnerabilidades relacionadas.
**Configuração segura no Kubernetes:**
- **Revisão contínua:** seus clusters frente a benchmarks reconhecidos (CIS, DISA STIG, NIST, DORA). `[CAPTURA 04]`
- **Prioridade clara:** por severidade e recurso afetado, com uma explicação de como corrigir.

---

## P5 · Pergunte e aja
**Título:** Pergunte aos seus dados e automatize a resposta
**Texto:** Com o **Dynatrace Assist** você consulta em linguagem natural o que os apps de segurança enxergam e também seus logs, traces e métricas. Ele gera e explica a consulta DQL para que você a verifique antes de agir.
**Para que serve:**
- **Investigar mais rápido:** picos de tráfego, varredura de endpoints, força bruta, dados sensíveis em logs ou indicadores de comprometimento, sem escrever a consulta à mão. `[CAPTURA 05]` `[CAPTURA 12]`
- **Do finding à ação:** salve a consulta em um *Notebook* e automatize os avisos com um *Workflow*, que executa a consulta e notifica por Slack ou e-mail.
**Mensagem-chave:** Da pergunta ao aviso, com Workflows
**Fórmula:** Pergunta + Consulta DQL + Workflow = Aviso automático

---

## P6 · Próximo passo
**Título:** Segurança com contexto, na mesma plataforma
**Por que Dynatrace:**
1. **Uma única plataforma** — Observabilidade e segurança compartilham dados, topologia e contexto: sem silos nem ferramentas para correlacionar manualmente.
2. **Prioridade pelo risco real** — O Dynatrace Security Score combina a severidade com a exposição e o uso em runtime de cada vulnerabilidade.
3. **Da detecção à ação** — Dynatrace Assist, Notebooks e Workflows transformam um finding em uma resposta, sem sair da plataforma.
**Dê o próximo passo:**
| Quero… | Onde |
|---|---|
| Testar a Dynatrace em um ambiente de demonstração | dynatrace.com/signup |
| Falar com um especialista | dynatrace.com/contact |
| Conhecer a plataforma de segurança | dynatrace.com/platform/application-security |
| Ler a documentação | docs.dynatrace.com/docs/secure |
