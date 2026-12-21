# PT · Guia de segurança com Dynatrace (12 páginas)

> Convenção: `[CAPTURA NN]` = captura de tela que você fornecerá (ver `screenshots-needed.md`). `{DPS}` = rodapé fixo com o aviso de consumo em todas as páginas.

## Rodapé fixo {DPS}
As capacidades da Dynatrace descritas neste guia (segurança, Dynatrace Assist, consultas DQL e automação) são cobradas por consumo no Dynatrace Platform Subscription (DPS). Ativá-las ou usá-las pode gerar consumo adicional. Consulte seu contrato e os dashboards de uso do DPS, ou fale com sua equipe de conta, antes de ativá-las em larga escala.

**Documento informativo não oficial:** não é uma publicação oficial da Dynatrace e não constitui aconselhamento, garantia ou compromisso contratual. Funcionalidades, nomes e condições de consumo podem mudar: consulte a documentação oficial e o seu contrato. Conteúdo fornecido "como está"; o autor não assume responsabilidade pelo seu uso.

---

## P1 · Capa
**Título:** Proteja o seu negócio com a Dynatrace
**Subtítulo:** Guia prático para detectar vulnerabilidades, bloquear ataques, melhorar a sua postura de segurança e analisar os seus dados com o Dynatrace Assist
**Aviso:** Documento informativo não oficial

---

## P2 · Por que agora
**Título:** O que é vulnerável, o que está sob ataque e o que está mal configurado
**Texto:** As aplicações modernas dependem de centenas de bibliotecas de terceiros, containers e serviços em nuvem. Cada um amplia a superfície de ataque, e os atacantes exploram vulnerabilidades em poucos dias. A Dynatrace já enxerga o seu ambiente em tempo de execução: pode dizer o que é vulnerável, o que está sendo atacado e o que está mal configurado.

**As 4 camadas:**
1. **Vulnerabilidades** — Quais bibliotecas e runtimes vulneráveis tenho em produção? → app *Vulnerabilities*
2. **Ataques** — Alguém está tentando explorá-las agora? → app *Threats & Exploits*
3. **Posture** — Meu Kubernetes e minha configuração seguem as boas práticas? → app *Security Posture Management*
4. **Logs, traces e análise com IA** — Busque outros sinais de ataque e pergunte em linguagem natural → *Dynatrace Assist*, *Notebooks*, *Workflows*

**Mensagem-chave:** Segurança a partir dos dados que você já tem na plataforma
**Fórmula:** Vulnerabilidades + Ataques + Posture + Logs e traces = Risco com contexto

---

## P3 · Antes de começar
**Título:** Requisitos e consumo
**Checklist:**
- ☐ OneAgent instalado nos hosts / Dynatrace Operator no Kubernetes
- ☐ Permissões para alterar *Settings* e acesso aos apps de segurança
- ☐ Para KSPM (parte do Security Posture Management): Dynatrace Operator 1.5.0 ou superior (recomendado Node Configuration Collector)
- ☐ Defina o scope inicial: um host group / cluster piloto antes de ativar em todo o ambiente
- ☐ Preveja uma reinicialização dos processos monitorados: a detecção code-level e o RAP passam a valer depois de reiniciá-los

**Para usar o Dynatrace Assist em modo agentic:**
- ☐ *Settings* → *Dynatrace Intelligence* → *Generative and agentic AI*: ative *Enable generative AI* e *Enable agentic AI* (para ver a página você precisa das policies Setting Reader e Setting Writer)
- ☐ Permissões de usuário para o Assist, por exemplo `ai:operator:execute`, `mcp-gateway:servers:invoke`, `davis-copilot:conversations:execute` e `davis-copilot:dql2nl:execute`, além de leitura dos dados do Grail que você quiser consultar
- ☐ Defina quais buckets ou tabelas o Assist pode consultar (consultas com contexto do ambiente são opt-in e aceitam exclusões)

**Como é cobrado:**
| Capacidade | Unidade de consumo (DPS) |
|---|---|
| Runtime Vulnerability Analytics (RVA) | GiB-hora de memória dos hosts monitorados |
| Runtime Application Protection (RAP) | GiB-hora de memória dos hosts monitorados |
| Security Posture Management (inclui KSPM) | Host-hora |
| Dynatrace Assist na UI (chat, Notebooks, Dashboards) | Sem licença à parte; as consultas DQL que ele executa consomem conforme os dados escaneados |
| Uso agentic fora da UI (ações de IA em Workflows, API, MCP) | AI Units, mais as consultas executadas |
**Aviso em destaque:** Estas capacidades, e o uso agentic do Assist fora da UI, geram consumo DPS. Comece com um scope limitado, meça o consumo e depois amplie. Você pode vê-lo em *Account Management → Subscription* e no dashboard "Usage – Application Security".

---

## P4 · Vulnerabilidades (1/2): ative
**App:** Vulnerabilities · **Capacidade:** Runtime Vulnerability Analytics (RVA)
**Título:** Descubra quais bibliotecas vulneráveis estão realmente em execução
**Passos:**
1. Abra *Settings* → *Analyze and alert* → *Application security* → *Vulnerability analytics*. `[CAPTURA 01]`
2. Ative a detecção em todo o ambiente, ou limite por host group / namespace Kubernetes para começar.
3. Aguarde alguns minutos e abra o app **Vulnerabilities**. `[CAPTURA 02]`

**O que você obtém:**
- **Visibilidade completa:** vulnerabilidades em bibliotecas de terceiros, runtimes e código próprio (third-party e code-level), sempre ligadas às affected entities: processos, serviços, hosts e pods.
- **Contexto de risco:** exposição à internet, dados sensíveis alcançáveis e se a função vulnerável é realmente usada em runtime, para saber quais importam de verdade.
- **Acompanhamento até o fechamento:** status, evolução e tentativas de exploração de cada vulnerabilidade, para saber quem precisa agir e se já foi resolvida.

---

## P5 · Vulnerabilidades (2/2): priorize
**Título:** De 1.000 CVEs para os 10 que importam
**Dynatrace Security Score (DSS):** parte do CVSS e o ajusta conforme a exposição à internet, os dados sensíveis alcançáveis e se a função vulnerável é usada em runtime. Escala 0,1 – 10.
**Como usar:**
- Ordene por *Dynatrace Security Score* e filtre por *Critical*/*High*. `[CAPTURA 03]`
- Abra o detalhe: os sinais que pontuam (exposição à internet, dados alcançáveis, funções vulneráveis em uso), o status e a remediação. `[CAPTURA 04]`
- Use o *Security Advisor* para resolver primeiro o que mais reduz o risco: uma única atualização pode fechar várias vulnerabilidades críticas. `[CAPTURA 05]`
**Destaque:** A Dynatrace identifica e monitora; a correção é aplicada pela sua equipe (atualizar a biblioteca, aplicar patch).

---

## P6 · Ataques (1/2): ative
**App:** Threats & Exploits · **Capacidade:** Runtime Application Protection (RAP)
**Título:** Detecte e bloqueie ataques contra as suas aplicações
**Passos:**
1. Abra *Settings* → *Analyze and alert* → *Application security* → *Application protection*. `[CAPTURA 06]`
2. Ative o *Runtime Application Protection* e reinicie os processos para que passe a valer. As regras padrão começam no modo **Monitor**: apenas detectam os ataques recebidos.
3. Depois de validar que não há falsos positivos, passe para **Block** para interromper os ataques. Use as *Allowlist rules* para excluir tráfego legítimo.
**O que detecta:** injeção de SQL, injeção de comandos, SSRF, JNDI injection (ex.: Log4Shell), entre outros.
**O que você obtém:**
- **Detecção em runtime:** ataques contra as suas aplicações detectados enquanto acontecem, não depois.
- **Controle gradual:** comece no Monitor e passe para Block de forma controlada, por tecnologia ou process group.
- **Contexto:** cada ataque é ligado às affected entities e às vulnerabilidades relacionadas.

---

## P7 · Ataques (2/2): investigue
**Título:** Veja quem tenta explorar as suas vulnerabilidades, em tempo real
**Como investigar:**
1. Abra o **Threats & Exploits** e revise os detection findings por severidade, tipo (SSRF, injeção de SQL…) e momento. `[CAPTURA 07]`
2. Abra um finding: o ator (IP) e a sua prevalência, o affected object e as related entities (processos, hosts, containers, clusters). `[CAPTURA 08]`
3. Use o *Explain finding* para obter uma explicação em linguagem natural.

---

## P8 · Posture: Security Posture Management
**App:** Security Posture Management · **Inclui:** Kubernetes Security Posture Management (KSPM)
**Título:** Configuração segura nos seus clusters, de forma contínua
**Passos:**
1. Configure o KSPM no seu `DynaKube` (Operator ≥ 1.5.0). A partir da 1.9.0 ele é habilitado automaticamente na primeira vez que um DynaKube com KSPM configurado é implantado.
2. Se não foi ativado automaticamente, abra *Settings* → *Analyze and alert* → *Application security* → *Kubernetes Security Posture Management* e ative *Enable Security Posture Management* (para o ambiente ou por cluster).
3. Abra **Security Posture Management**: conformidade por padrão (Security Essentials, CIS, DISA STIG, DORA, NIST) e por severidade. `[CAPTURA 10]`
4. Em *Assessment results*, abra uma regra com falha: recursos avaliados, propriedades de configuração relevantes e *Explain assessment*. `[CAPTURA 11]`
**O que detecta:** más configurações, hardening e possíveis descumprimentos de benchmarks reconhecidos.
**Nota:** cobertura por cluster de até 100 nodes e 3.000 pods.

---

## P9 · Dynatrace Assist (1/2): pergunte
**Título:** Pergunte ao Assist sobre seus sinais de segurança
**Texto:** Use o **Dynatrace Assist** para consultar em linguagem natural o que *Vulnerabilities*, *Threats & Exploits* e *Security Posture Management* enxergam, e também seus logs, traces e métricas no Grail. Ele gera e explica a consulta DQL para que você a verifique e a salve em um *Notebook* ou *Dashboard*.
| Quero saber… | Pergunte ao Assist |
|---|---|
| § Sinais dos apps de segurança | |
| O que é urgente | "Quais vulnerabilidades críticas estão expostas à internet e têm funções vulneráveis em uso?" |
| Quais bibliotecas | "Quais bibliotecas vulneráveis afetam meus serviços de produção?" |
| Que ataques há | "Mostre os ataques detectados nas últimas 24 horas por tipo e serviço" |
| Posture K8s | "Quais clusters descumprem regras de severidade alta e por quê?" |
| Resumo | "Resuma minha postura de segurança desta semana" |
| § Logs e traces: outros vetores de ataque | |
| Picos de tráfego (DoS, scraping, credential stuffing) | "Houve picos anômalos de requests no serviço de login nas últimas 24 horas? De quais IPs?" |
| Varredura de endpoints | "Mostre os endpoints com mais respostas 404 na última hora e os IPs que os consultam" |
| Força bruta | "Quais IPs acumulam mais respostas 401 ou 403 contra o mesmo endpoint?" |
| Dados sensíveis em logs | "Busque nos logs padrões de cartão de crédito, tokens, senhas ou API keys" |
| Tentativas de injeção | "Há requests com padrões de injeção de SQL ou path traversal em URLs ou parâmetros?" |
| Indicadores de comprometimento (IoC) | "Algum destes IPs ou domínios aparece nos meus logs ou traces?" |
**Fluxo recomendado:** Pergunte → revise a consulta DQL e valide o resultado → salve em um Notebook → automatize o aviso com um Workflow
**Nota:** consultas DQL sobre logs e traces consomem DPS conforme o volume de dados escaneado (exceto consultas incluídas em buckets de logs com *Retain with Included Queries*). Restrinja o intervalo de tempo e filtre cedo para reduzi-lo.

---

## P10 · Dynatrace Assist (2/2): exemplos
**Titular:** Da pergunta à resposta, com a consulta à vista
**Texto:** O Assist responde com um resumo, as entidades afetadas e a consulta DQL executada, para que você verifique o resultado antes de agir. São duas conversas distintas, mostradas como exemplos independentes.
**O que observar:**
- **Contexto de segurança:** à esquerda, vulnerabilidades críticas expostas à internet com funções vulneráveis em uso, e os processos e workloads afetados.
- **Consulta visível:** a etapa *Run query* permite revisar o DQL antes de confiar no resultado.
- **Logs e traces:** à direita, outra conversa distinta detecta picos anômalos de requests em rotas de login e os IPs de origem. `[CAPTURA 12]`

---

## P11 · Do finding à ação
**Título:** Automatize a resposta e meça o progresso
**Peças da plataforma:**
- **Workflows** — automatize avisos e ações diante de um problema ou de um finding de segurança. Por exemplo, o template *Security Association Agent* cruza os problemas do Davis com os findings de segurança das entidades afetadas e avisa por Slack e e-mail a partir de um limite de score (usa IA generativa, portanto consome AI Units). `[CAPTURA 13]`
- **Notebooks** — investigue com DQL sobre eventos de segurança.
- **Dashboards** — o dashboard *Vulnerability risk exposure* (Ready-made) resume vulnerabilidades, processos e pacotes afetados, com filtros por host, cluster e namespace. `[CAPTURA 14]`
**Plano de 30 dias:**
| Semana | Objetivo |
|---|---|
| 1 | Ativar o RVA em um scope piloto e revisar o consumo DPS |
| 2 | Ativar o RAP em modo Monitor e o Security Posture Management (KSPM) em um cluster |
| 3 | Criar Workflows de aviso e um Dashboard de segurança |
| 4 | Passar o RAP para Block onde couber, ampliar o scope e definir KPIs (ex.: tempo de remediação) |

---

## P12 · Mais informações
**Título:** Segurança com contexto, na mesma plataforma
**Por que Dynatrace:**
1. **Uma única plataforma** — Observabilidade e segurança compartilham dados, topologia e contexto: sem silos nem ferramentas para correlacionar manualmente.
2. **Prioridade pelo risco real** — O Dynatrace Security Score combina a severidade com a exposição e o uso em runtime de cada vulnerabilidade.
3. **Da detecção à ação** — Dynatrace Assist, Notebooks e Workflows transformam um finding em uma resposta, sem sair da plataforma.
**Onde continuar aprendendo:**
| Recurso | Onde encontrar |
|---|---|
| Documentação de segurança | docs.dynatrace.com/docs/secure |
| Blog da Dynatrace | dynatrace.com/news/blog |
| Dynatrace Community | community.dynatrace.com |
| Dynatrace University | university.dynatrace.com |
| Teste a Dynatrace em um ambiente de demonstração | dynatrace.com/signup |
