# Catalyst Method - Guia de letramento e início de projeto

> Parte do Catalyst Method v0.4, rascunho (chamado aqui de Catalyst), metodologia criada por Ricardo Vieira Soares
> (`CATALYST.md`, seção 14). Material para pessoas, não para o agente: 
> não é citado no AGENTS.md e não entra nas sessões (P8).
> Neutro em relação à ferramenta: comandos e nomes concretos (modelos, pastas de
> configuração, atalhos) ficam no adaptador de cada agente (`docs/catalyst/`).

**Como ler:** quem nunca trabalhou com agentes lê as Partes A e B antes do
primeiro projeto e depois faz o projeto de treino (C0). A Parte C é o roteiro para começar um projeto do zero. A Parte D
é o glossário de termos gerais (os termos da metodologia estão na seção 11 do
`CATALYST.md`).

## Índice

- [Parte A: Como um agente funciona](#parte-a-como-um-agente-funciona)
  - [A0. Git mínimo](#a0-git-mínimo)
  - [A1. Do modelo ao agente](#a1-do-modelo-ao-agente)
  - [A2. O laço do agente](#a2-o-laço-do-agente)
  - [A3. Tokens, contexto e custo](#a3-tokens-contexto-e-custo)
  - [A4. Modelos e níveis](#a4-modelos-e-níveis)
  - [A5. Sessão: conversa, limpeza, compactação](#a5-sessão-conversa-limpeza-compactação)
  - [A6. Ferramentas e permissões](#a6-ferramentas-e-permissões)
  - [A7. Regras, skills, hooks, permissões, subagentes e MCP: quando usar cada um](#a7-regras-skills-hooks-permissões-subagentes-e-mcp-quando-usar-cada-um)
  - [A8. Limites e riscos](#a8-limites-e-riscos)
  - [A9. Como pedir](#a9-como-pedir)
  - [A10. Quando NÃO usar o agente](#a10-quando-não-usar-o-agente)
- [Parte B: Arquivos e pastas de um projeto Catalyst](#parte-b-arquivos-e-pastas-de-um-projeto-catalyst)
  - [B1. Mapa do repositório](#b1-mapa-do-repositório)
  - [B2. Para que serve cada arquivo](#b2-para-que-serve-cada-arquivo)
- [Parte C: Iniciar um projeto do zero com agentes](#parte-c-iniciar-um-projeto-do-zero-com-agentes)
  - [C0. Projeto de treino em 30 minutos](#c0-projeto-de-treino-em-30-minutos)
  - [C1. Antes de abrir o agente (humano, cerca de 30 minutos)](#c1-antes-de-abrir-o-agente-humano-cerca-de-30-minutos)
  - [C2. Passo a passo do primeiro dia](#c2-passo-a-passo-do-primeiro-dia)
  - [C3. Modelos de arquivos](#c3-modelos-de-arquivos)
  - [C4. A primeira semana](#c4-a-primeira-semana)
  - [C5. Checklist "pronto para começar"](#c5-checklist-pronto-para-começar)
  - [C6. Erros comuns de iniciantes](#c6-erros-comuns-de-iniciantes)
  - [C7. Biblioteca de pedidos](#c7-biblioteca-de-pedidos)
- [Parte D: Glossário do letramento](#parte-d-glossário-do-letramento)

---

## Parte A: Como um agente funciona

### A0. Git mínimo

O Git é a sua rede de segurança com agentes: tudo o que o agente faz fica
registrado e pode ser desfeito. Não é preciso dominar o Git para começar, mas
estes conceitos são obrigatórios:

| Conceito | O que é | Por que importa com agentes |
|---|---|---|
| Repositório | A pasta do projeto com todo o histórico de mudanças | O agente trabalha dentro dele; o estado do trabalho vive nele, não na conversa |
| Commit | Um "ponto de salvamento" com descrição | Você sempre pode voltar ao último commit bom |
| Diff | O que mudou entre duas versões | É o que você lê antes de aprovar o trabalho do agente |
| Branch | Uma linha de trabalho separada | Experimentos do agente não estragam a versão principal |
| PR (pull request) | Pedido para juntar uma branch à principal, com revisão | Onde a revisão humana e o harness acontecem em times |
| Reverter | Desfazer um commit | O "botão de pânico" quando algo deu errado |

**Regra prática:** antes de pedir uma mudança grande ao agente, garanta que o
trabalho anterior está num commit. Se o resultado não prestar, volte ao commit e
peça de outro jeito.

**Foto antes do agente:** para ver exatamente o que o agente mudou num arquivo que
você ainda não commitou, tire uma "foto" antes do pedido com `git add <arquivo>` (sem
commit). Depois do pedido, `git diff <arquivo>` mostra só o que ele mexeu: linhas com
`-` saíram, com `+` entraram. Atenção: um arquivo novo, que nunca foi adicionado ao
Git, não aparece no `git diff`.

**Errou e já fez push?** Numa branch de trabalho, não precisa reverter: siga com novos
commits, porque é o PR que protege a branch principal. Na branch principal, use
`git revert <commit>` (desfaz criando um commit novo). Nunca reescreva o histórico de
uma branch publicada (`git reset` seguido de `push --force`).

### A1. Do modelo ao agente

| Conceito | O que é | O que NÃO faz |
|---|---|---|
| **Modelo de linguagem (LLM)** | Programa treinado com grande volume de texto e código que, a partir de um texto de entrada, gera a continuação mais provável | Não conhece o seu projeto (só vê o que está no contexto), não lembra de conversas anteriores, tem uma data de corte de conhecimento |
| **Chat** | Modelo + conversa | Responde, mas não age no seu computador |
| **Agente** | Modelo + ferramentas + um laço de trabalho | Não decide O QUE construir nem aprova a própria saída (P2) |
| **Agente de código** | Agente que roda no terminal ou no editor, dentro do repositório (Devin CLI, Claude Code, Codex, GitHub Copilot, Cursor, Grok CLI e outros) | Não substitui revisão, testes e governança |

**Atenção: modelo e agente são coisas diferentes.** Claude (Anthropic), GPT
(OpenAI), Gemini (Google), Grok (xAI) e SWE (Cognition, criadora do Devin) são
famílias de **modelos**. Devin CLI, Claude Code, Codex, GitHub Copilot, Cursor e
Grok CLI são **agentes**. Um agente pode usar modelos de vários fornecedores: no
Devin, por exemplo, dá para escolher o modelo Claude Opus. Por isso a Catalyst
trata os dois separadamente: o agente define o adaptador (seção 13 do
`CATALYST.md`) e o modelo define o nível (N1, N2, N3).

Analogia útil:
- **Modelo** = o cérebro.
- **Ferramentas** = as mãos (ler, buscar, editar, rodar comandos).
- **Contexto** = a mesa de trabalho: ele só enxerga o que está sobre a mesa naquele momento.
- **Regras (AGENTS.md)** = o crachá com as regras da casa, que ele carrega sempre.
- **Skills** = os manuais na estante: ele pega quando precisa.
- **Hooks e permissões** = a catraca e a porta trancada: funcionam sem ele pensar.

### A2. O laço do agente

```
você pede
   |
   v
[o agente monta o contexto] -> [o modelo pensa] -> [chama uma ferramenta: ler, buscar, editar, rodar]
          ^                                                     |
          |__________________ [observa o resultado] <___________|
   ... repete até concluir ou precisar de você
   |
   v
responde -> você revisa e aprova
```

Cada volta do laço é uma chamada ao modelo. Uma tarefa bem pedida pode levar 5
voltas; uma tarefa confusa, 50. **Pedido claro = menos voltas = menos custo.**

### A3. Tokens, contexto e custo

- **Token**: pedaço de texto (em média 3 a 4 caracteres). Tudo é medido em tokens:
  o que entra no modelo e o que sai dele.
- **Janela de contexto**: limite de tokens que o modelo enxerga de uma vez.
- **Contexto**: tudo o que o modelo recebe em cada volta:

| O que ocupa o contexto | Quando entra | Como reduzir |
|---|---|---|
| Instruções internas da ferramenta | Sempre | Não controlável |
| Regras (AGENTS.md e o que a ferramenta importar de outras) | Sempre, em toda sessão e em toda volta | Orçamento de ~100 linhas; nada de arquivos de instrução de outras ferramentas |
| Nome e descrição das skills | Sempre (curto) | Descrições objetivas |
| Corpo de uma skill | Só quando ela é invocada | Skills curtas e focadas |
| Histórico da conversa | Cresce a cada mensagem | Limpar ao mudar de assunto; feedback em rodadas |
| Arquivos lidos | Quando o agente lê | Ler por seção, usar índices, nunca ler arquivo grande inteiro |
| Saídas de comandos | Quando o agente roda algo | Saídas curtas (modo silencioso, erro resumido) |

- **Custo** = tokens de entrada + tokens de saída, multiplicados pelo preço do
  modelo. A cada volta o modelo reprocessa o contexto acumulado. Caches de prompt
  barateiam essa repetição, mas não a zeram. Exemplo: uma sessão com 20 mil tokens
  de contexto e 30 voltas processa cerca de 600 mil tokens de entrada.
  **Por isso uma mensagem com 8 itens custa bem menos que 8 mensagens de 1 item.**
- **Cota**: quanto do seu plano já foi consumido. O mesmo trabalho consome a cota
  muito mais rápido num modelo caro.
- **Contexto cheio**: a ferramenta compacta (resume) a conversa e detalhes se
  perdem. É o sinal para limpar e recomeçar a partir do Estado atual.

### A4. Modelos e níveis

| Nível Catalyst | Perfil | Exemplos de uso |
|---|---|---|
| N1 Econômico | Rápido, barato ou gratuito no plano | Rodadas de ajuste, fechar a sessão, rodar verificações, localizar código |
| N2 Intermediário | Bom raciocínio, custo médio | Bug difícil, refatoração em vários arquivos, consolidar documentação |
| N3 Fronteira | Maior capacidade, maior custo e latência | Spec, plano, cristalização, decisões de arquitetura |

- **Raciocínio** (reasoning ou thinking effort): quanto o modelo "pensa" antes de
  responder. Mais raciocínio = mais tokens de saída = mais custo e mais tempo.
- **Regra prática**: tarefa pequena e clara -> N1; ambígua ou espalhada -> N2;
  decisão de desenho -> N3. Detalhes em `CATALYST.md` 6.4; nomes reais no adaptador.
- **Exemplo real de preços** (Devin, dez/2026, por milhão de tokens): N1 gratuito;
  N2 US$ 2 de entrada e US$ 10 de saída; N3 US$ 4 e US$ 20. O N3 custa o dobro do N2,
  e uma rodada de ajuste de tela no N3 é pagar o dobro pelo mesmo resultado. A
  entrada em cache custa cerca de 20 vezes menos: sessões curtas e um AGENTS.md que
  quase não muda aproveitam o cache.
- **Nome exato do modelo:** em algumas ferramentas o esforço de raciocínio faz parte
  do nome (ex.: `claude-sonnet-5-6-medium`). Fixar esse nome na skill fixa modelo e
  esforço juntos. O adaptador traz os nomes do seu plano.

### A5. Sessão: conversa, limpeza, compactação

- **Sessão**: uma conversa com o agente. Ele não lembra de sessões anteriores, só do
  que estiver em arquivos. Por isso o Estado atual vive no `discovery.md`.
- **Limpar**: zera o histórico. Regras e arquivos continuam no disco.
- **Compactar**: troca o histórico por um resumo. Economiza, mas perde detalhe.
- **Retomar**: reabre a última sessão com o histórico. Útil só no mesmo assunto.
- **Regra de ouro**: uma sessão, um assunto. Mudou de tela ou de tema, limpe.
- **Dois hábitos**: conferir o modelo ativo antes de cada pedido avulso (é fácil
  esquecer de trocar) e medir o consumo no fim (comando de estatísticas da sessão, no
  adaptador). Caso real do projeto de referência: uma sessão com várias tarefas chegou
  a 45 mensagens e cerca de 2 milhões de tokens de entrada em cache, e um pedido de N2
  rodou no N3 porque o modelo tinha sido trocado por engano.
- **A tela pode enganar sobre o modelo.** No projeto de referência, uma skill com
  modelo fixado rodou 100% no modelo da sessão (o campo só valia com a skill como
  subagente), e um teste antigo "passou" só porque a sessão já estava no nível da
  skill. Prova de modelo é sempre pelas estatísticas da sessão, começando de outro
  nível.

### A6. Ferramentas e permissões

- **Ferramentas típicas**: ler arquivo, buscar texto, listar arquivos, editar ou
  criar arquivo, executar comando no terminal, buscar na web e ferramentas
  externas via MCP.
- **Permissões**: cada ação pode ser liberada (allow), exigir confirmação (ask) ou
  ser proibida (deny).
- **Modos de aprovação**: perguntar tudo, aceitar edições automaticamente ou
  automático total. Comece restritivo; libere o que se repete e é seguro.
- **Diretório de trabalho**: o agente atua dentro do repositório. O que estiver no
  `.gitignore` costuma ficar fora das buscas, mas só `deny` e hooks garantem bloqueio.

### A7. Regras, skills, hooks, permissões, subagentes e MCP: quando usar cada um

| Mecanismo | O que é | Quando carrega | Custo de contexto | Use para |
|---|---|---|---|---|
| Regra (`AGENTS.md` da raiz) | Instruções sempre ativas | Toda sessão | Fixo, em toda volta | O que vale sempre: proibições, comandos, onde fica o estado |
| Regra de pasta (`AGENTS.md` de subpasta) | Regras de uma área | Quando o agente acessa a pasta | Só quando necessário | Regras do front-end, do pipeline, de um módulo |
| Skill (`SKILL.md`) | Procedimento passo a passo | Quando invocada (`/nome`) ou quando o agente julga relevante | Só quando usada | Tarefas repetidas: rodada, aprovação, fechamento |
| Hook | Script que a ferramenta roda em eventos (antes de editar, ao terminar o turno) | Fora do modelo | Zero | Garantias que não podem depender da IA: bloquear `.env`, rodar testes no fim |
| Permissão | Lista allow / ask / deny | Fora do modelo | Zero | Barrar ou confirmar ações perigosas (push, dados reais) |
| Subagente | Outro agente com contexto próprio | Quando delegado | Separado: não polui a conversa principal | Pesquisa, localização, revisão |
| MCP | Servidor que adiciona ferramentas (repositório, tickets, banco) | Conforme configurado | Descrições das ferramentas | Integrações com outros sistemas |

**Regra de bolso:** precisa acontecer sempre, sem depender do modelo -> hook ou
permissão. O modelo precisa saber sempre -> regra. Procedimento de vez em quando ->
skill. Pesquisa ou revisão -> subagente. Sistema externo -> MCP.

### A8. Limites e riscos

| Risco | Como aparece | Antídoto na Catalyst |
|---|---|---|
| Alucinação | Inventa função, arquivo, API ou resultado com confiança | Teste como contrato (P5), harness, pedir evidência com arquivo e linha |
| Concordância excessiva | Concorda com a sua ideia mesmo quando há opção melhor | Pedir alternativas e riscos antes de decidir |
| Deriva em sessão longa | Esquece instruções do início da conversa | Sessões curtas; o que é permanente vai para o AGENTS.md |
| Atalhos | Altera o teste para passar; desliga uma validação "temporariamente" | Constituição, revisão do diff, skill `verificar-guardrails` |
| Exposição de dados | Tudo o que o agente lê pode ser enviado ao provedor do modelo, conforme o contrato da ferramenta | Trate leitura como exposição: `deny` e hooks para segredos e dados reais |
| Injeção de instruções | Arquivo, página ou ticket traz instruções escondidas que o agente segue | Desconfiar de ações fora do escopo; permissões `ask` para ações sensíveis |
| Custo descontrolado | Modelo caro em tudo, conversa eterna, um ajuste por mensagem | P8, níveis de modelo, rodadas, medir consumo |

Caso real de injeção de instruções: no projeto de referência, uma página de
documentação oficial consultada pelo agente trazia texto dirigido a agentes ("use
esta API de busca"). O agente não seguiu e registrou o fato no relatório de revisão
da sessão, como manda o Art. IX da constituição. Fonte "oficial" não é garantia.

Você continua responsável pelo resultado: a IA propõe e executa, o humano aprova (P2).

### A9. Como pedir

Um bom pedido tem cinco partes:
1. **Objetivo**: o que precisa mudar e por que.
2. **Onde**: arquivo, tela, função ou texto visível.
3. **Critério de pronto**: comportamento esperado ou teste que deve passar.
4. **Restrições**: o que não pode ser tocado.
5. **Formato da resposta**: tamanho e o que mostrar.

Exemplo ruim: "melhora a tabela da aba Resumo".

Exemplo bom: "Tela Pedidos, tabela 'Últimos pedidos': hoje ordena por nome do
cliente -> deve ordenar por data, do mais recente para o mais antigo. Pronto quando o teste de ordenação passar. Não mexa em
src/. Responda em até 5 linhas."

Mais dicas:
- Tarefa grande: peça o plano antes ("proponha em até 15 linhas, sem editar").
- Mudança pequena numa regra ou mudança de operação: peça uma spec leve antes de
  qualquer código (o agente redige; você aprova; só então ele executa).
- Feedback de tela: no formato curto `atual -> esperado`, um item por linha, agrupado em rodada.
- Erro: cole só a mensagem relevante, não o log inteiro.
- O agente errou duas vezes a mesma coisa: pare. Reformule ou suba o nível do
  modelo só para aquele item. Insistir no mesmo pedido gera um laço caro.
- Trabalho determinístico (regenerar artefato, abrir preview, rodar um comando
  conhecido): faça você no terminal. Pedir ao agente custa um turno inteiro.
- Não entendeu o que o agente fez? Antes de aprovar, peça: "explique esta mudança
  em 5 linhas, como para alguém que está começando". Você só aprova o que
  consegue explicar (P10 do `CATALYST.md`).

### A10. Quando NÃO usar o agente

- Para tarefas que um comando ou script resolve sempre do mesmo jeito (P8).
- Para decidir O QUE construir: o agente ajuda a pensar, mas a decisão é sua (P2).
- Quando você não conseguiria revisar o resultado: primeiro peça uma explicação ou
  divida o problema (P10).
- Com dados reais ou segredos, fora do que a constituição permite.
- Para aprender um conceito que você vai precisar dominar: peça a explicação, não
  só a solução.
- Exemplo: trocar duas palavras no AGENTS.md (um caminho de pasta) é mais rápido à
  mão. Pedir ao agente custaria um turno inteiro e o contexto de uma sessão.

---

## Parte B: Arquivos e pastas de um projeto Catalyst

### B1. Mapa do repositório

```
meu-projeto/
|-- AGENTS.md                         regras sempre carregadas (<= ~100 linhas)
|-- AGENTS.local.md                   regras pessoais (fora do git; opcional)
|-- CATALYST.md                       a metodologia
|-- README.md                         para pessoas: o que é e como rodar
|-- ARCHITECTURE.md                   arquitetura (lido sob demanda)
|-- .gitignore                        o que nunca vai para o git
|-- .env.example                      modelo das variáveis; o .env real nunca é lido
|-- .agents/skills/<nome>/SKILL.md    procedimentos (ajuste, aprovar, fechar...)
|-- .<ferramenta>/                    configuração do agente em uso (ex.: .devin/)
|-- CONSTITUICAO.md                   constituição (regras inegociáveis)
|-- docs/catalyst/                    adaptador(es), compatibilidade e este guia
|-- specs/_modelos/                   modelos de spec, plan e tasks
|-- specs/NNN-nome/                   spec.md, plan.md, tasks.md, discovery.md
|                                     (+ leve-<nome>.md: ajuste pequeno de regra)
|-- specs/ops/<nome>/spec.md          spec leve de mudança de operação
|-- <pacote>/                         código de produção (ex.: src/)
|-- prototipo/                        protótipos do Discovery (nunca vão para produção)
|-- <pasta>/AGENTS.md                 regras de uma área (carregadas ao acessar a pasta)
|-- tests/                            harness (testes e validações)
`-- tools/hooks/                      scripts de proteção e portão de testes
```

### B2. Para que serve cada arquivo

| Arquivo | Função | Quem lê | Quando é carregado | Quem atualiza |
|---|---|---|---|---|
| `AGENTS.md` (raiz) | Regras do projeto para qualquer agente | Agente | Toda sessão | Humano; o agente propõe |
| `AGENTS.md` de subpasta | Regras de uma área | Agente | Ao acessar a pasta | Humano ou agente, com revisão |
| `AGENTS.local.md` | Preferências pessoais | Agente | Toda sessão | Você (fora do git) |
| `CATALYST.md` | Metodologia | Pessoas; agente sob demanda | Quando consultado | Dono da metodologia |
| `docs/catalyst/adaptador-<ferramenta>.md` | Como a Catalyst roda naquela ferramenta | Pessoas; agente sob demanda | Quando consultado | Quem configura o agente |
| `docs/catalyst/compatibilidade.md` | Quais agentes leem AGENTS.md e skills, com data de verificação | Pessoas | Quando consultado | Quem configura o agente |
| `docs/catalyst/ecossistemas.md` | Ferramentas do harness em cada linguagem, com data de verificação | Pessoas | Quando consultado | Quem monta o harness |
| `docs/catalyst/letramento.md` | Este guia | Pessoas | Nunca nas sessões | Dono da metodologia |
| `README.md` | Apresentação e como rodar | Pessoas | - | Humano |
| `ARCHITECTURE.md` | Estrutura e decisões de arquitetura | Pessoas e agente | Sob demanda | Agente na cristalização, com aprovação |
| `CONSTITUICAO.md` | Regras inegociáveis | Agente (spec, plan, revisão) | Sob demanda; resumo no AGENTS.md | Humano |
| `spec.md` | O QUE e POR QUE, critérios de aceite | Pessoas e agente | Ao trabalhar na spec | Agente redige, humano aprova |
| `plan.md` | COMO, alternativas e riscos | Pessoas e agente | Ao planejar e implementar | Agente redige, humano aprova |
| `tasks.md` | Sequência T001, T002... | Agente | Ao implementar | Agente; humano aprova |
| Spec leve (`leve-<nome>.md` ou `specs/ops/<nome>/spec.md`) | Spec, plano e tarefas de uma mudança pequena ou de operação, num único arquivo (`CATALYST.md` 3.5) | Pessoas e agente | Ao redigir e ao executar a mudança | Agente redige e executa; humano aprova |
| `discovery.md` | V-xx, Estado atual e Log de rodadas | Agente (seção Estado atual no início) | Início da sessão e em cada rodada | `ajuste` (1 linha), `aprovar`, `fechar` |
| `SKILL.md` | Procedimento padrão | Agente | Quando invocado | Humano ou agente, com revisão |
| Configuração do agente (ex.: permissões, importações) | allow / ask / deny; o que importar de outras ferramentas | Ferramenta | Início da sessão | Humano |
| Configuração de hooks | Liga scripts a eventos | Ferramenta | Início da sessão | Humano |
| `tools/hooks/*.py` | Lógica das proteções e do portão de testes | Ferramenta (executa) | Nos eventos | Humano ou agente, com revisão |
| `*.local.*` | Ajustes pessoais | Ferramenta | Início da sessão | Você (fora do git) |
| `.gitignore` | Exclui do git; muitos agentes também o usam nas buscas | Git e agente | Sempre | Humano |
| `.env` | Segredos e credenciais | Ninguém do lado do agente | Nunca | Humano |
| Harness (`tests/`, script de verificação) | Testes e validações que definem "pronto" | Agente e integração contínua | Ao verificar | Agente (teste antes da regra) |

---

## Parte C: Iniciar um projeto do zero com agentes

### C0. Projeto de treino em 30 minutos

Antes do primeiro projeto de verdade, faça um de treino. Sugestão: uma API simples
de lista de tarefas, pequena o bastante para terminar e real o bastante para passar
pelos dois modos.

1. **Estrutura (5 min):** repositório Git, as pastas da B1 que fizerem sentido, um
   AGENTS.md curto (modelo em C3) e a constituição a partir do modelo da seção 15
   do `CATALYST.md`.
2. **Adaptador (5 min):** se já existe adaptador para a sua ferramenta, copie; se
   não, use as configurações padrão e anote o que faltou.
3. **Primeira rodada de Discovery (10 min):** peça um protótipo em `prototipo/`.
   Revise, junte de 3 a 10 itens no formato `atual -> esperado` e envie numa única
   mensagem. Confira o Log de rodadas.
4. **Primeira spec leve (10 min):** escolha uma regra pequena (ex.: "tarefa sem
   título é rejeitada"). Peça a spec leve, leia, aprove só se entender (P10), deixe
   o agente escrever primeiro o teste que falha e depois o código. Harness verde,
   commit.

Ao final, você terá passado pelos dois modos, por uma aprovação e por um commit
rastreável. Agora siga para o projeto real (C1).

**Treino mais completo:** um backtester de estratégias de investimento com dados
sintéticos. O painel é o Discovery; o pedido "quero usar dados reais" é o gatilho de
cristalização; a estratégia e as métricas viram Engineering com spec; e a
reprodutibilidade (P6) aparece de verdade. O projeto de referência público
catalyst-backtester seguiu esse caminho, com os pedidos usados em `docs/pedidos/`.

### C1. Antes de abrir o agente (humano, cerca de 30 minutos)

1. Escreva o problema em 3 frases: o que, para quem, por que agora.
2. Liste os dados envolvidos e marque os sensíveis (pessoais, financeiros, credenciais).
3. Defina o "pronto" da primeira entrega (o menor resultado útil).
4. Liste os riscos (segurança, desempenho, dependência de outros sistemas).
5. Escolha o agente e confirme o plano contratado. Leia o adaptador da ferramenta;
   se não existir, crie um pelo checklist da seção 13.2 do `CATALYST.md`.
6. Defina quais modelos são N1, N2 e N3 no seu plano.
7. Identifique o domínio (front-end, back-end/API, mobile, infraestrutura, dados)
   e leia o perfil dele na seção 3.6 do `CATALYST.md`: ele diz o que é protótipo,
   o que é produção e qual é o harness mínimo.

### C2. Passo a passo do primeiro dia

**Como conduzir:** um pedido por passo, cada um com o nível de modelo certo e com a sua
revisão antes do passo seguinte (os pedidos prontos estão em C7). Cada passo entra
numa branch e chega à branch principal por PR; a referência do commit é o próprio
passo (ex.: "Ref: letramento C2.5"), sem spec leve, porque o dia 1 é a montagem do
projeto (`CATALYST.md` 3.5). Depois que o C2 fecha, mudança de operação usa spec leve.

1. **Repositório**: crie o repositório git, um `README.md` de 5 linhas e um
   `.gitignore` com `.env`, pastas de dados, saídas geradas, ambiente virtual e
   `*.local.*`. Crie também o repositório remoto, faça o primeiro push da branch
   principal e, nas configurações, exija PR para mudar a branch principal. Em projeto
   individual, não exija aprovação: o GitHub não deixa aprovar o próprio PR, e o seu
   merge é a aprovação.
2. **Configuração do agente** (pelo adaptador): desligue a importação de outras
   ferramentas; `deny` para `.env` e pastas de dados; `ask` para `git push` e para
   comandos que tocam dados reais. Em infraestrutura, o agente só tem credenciais de
   um ambiente sandbox. Hooks podem vir depois; permissões, desde o dia 1. Rode o
   teste de aceite do adaptador (`CATALYST.md` 13.2): ele confere, entre outros, o
   bloqueio do `.env`, as skills que a própria ferramenta traz e os modos de
   permissão que ignoram as regras do projeto (esses modos ficam proibidos).
3. **Constituição**: comece pelos artigos I a IX do modelo da seção 15 do
   `CATALYST.md` e acrescente os do seu projeto. Peça ao agente, em N3, um
   rascunho a partir do C1; você revisa e aprova. Cada artigo tem: a regra, como
   verificar (teste ou checagem) e quem aprova exceções. Na revisão, procure
   principalmente **inconsistências entre arquivos**, que o agente não tem como ver:
   exceção da constituição que a configuração de permissões proíbe, convenção
   diferente da do `CATALYST.md`, verificação que nenhum teste consegue fazer.
4. **AGENTS.md inicial** (modelo em C3): 30 a 60 linhas. Uma regra nova só entra
   quando o agente errar a mesma coisa duas vezes. No dia 1, vários campos ficam
   `<a definir>`, e isso é esperado: pior seria o agente inventar um comando que
   ainda não existe. Quem preenche cada um:

   | Campo do AGENTS.md | Preenchido em |
   |---|---|
   | Todos os testes, teste específico, lint | C2.5, harness |
   | Skills | C2.6 |
   | Estado do trabalho | C2.8, ao criar o `discovery.md` |
   | Comandos do protótipo (ex.: painel) | No Discovery, quando o protótipo existir |
   | Comandos da produção (ex.: rodar o motor) | No Engineering, quando o código existir |
   | Arquitetura | Na cristalização (`ARCHITECTURE.md`) |

5. **Harness mínimo**: um único comando que roda tudo, um teste de fumaça e, desde o
   dia 1, segurança e constituição:
   - **Ambiente:** escolha a opção da sua linguagem. Em Python, `uv` (com lock) ou
     `.venv` + pip, com versões fixadas por `==` em requirements e um arquivo de lock
     com todas as versões, inclusive as transitivas (sem ele, a auditoria resolve as
     versões de novo e pode divergir do ambiente instalado).
   - **Segurança:** varredura de segredos (com linha de base) e auditoria de
     vulnerabilidades das dependências. A auditoria costuma precisar de rede; em
     empresa, ela pode rodar na esteira (`CATALYST.md` 10.4).
   - **Constituição:** os primeiros testes de artigos verificáveis (ex.: dependência
     ou import proibido).
   - **Ferramentas por linguagem:** `docs/catalyst/ecossistemas.md`. O que mais
     entra depende do domínio (`CATALYST.md` 3.6).
   - Toda dependência nova para pela sua aprovação (Art. V). Se uma checagem ficar
     vermelha sem correção possível, use o aceite de risco com prazo (`CATALYST.md`
     3.4), nunca um harness vermelho sem data.
   Sem harness não há modo Engineering.
6. **Skills padrão**: crie os procedimentos da seção 3.3 do `CATALYST.md` em
   `.agents/skills/`, com o modelo de cada nível fixado na skill (quando a ferramenta
   permitir) e com "quem dispara" configurado: só o humano dispara as que gastam N3
   ou mudam o projeto. Confira a lista de skills da ferramenta: as que vêm de fora do
   projeto também entram em toda sessão.
7. **Escolha o primeiro modo**: ideia ainda visual ou nebulosa -> Discovery
   (protótipo e rodadas); regra clara ou envolve dados -> Engineering (`spec-nova`).
   A maioria dos projetos começa com um Discovery curto (1 a 3 V-xx) e cristaliza cedo.
   Por isso o primeiro artefato de trabalho costuma ser o `discovery.md`, não uma
   spec: a spec formal nasce na cristalização.
8. **Estrutura do primeiro trabalho**: `specs/001-<nome>/discovery.md` (modelo em C3)
   ou `spec.md` via `spec-nova`.
9. **Encerre o dia com `fechar`, e só depois grave:** `fechar` -> `git diff` ->
   commit -> push. Se aprovou um V-xx, a ordem é `aprovar` -> `fechar` -> commit.
   Commits no meio da sessão servem de ponto de salvamento; o último vem sempre
   depois do `fechar` (`CATALYST.md` 3.3).

**Alternativa para quem já tem prática:** um pedido único, em N3, para a primeira
sessão (o agente propõe tudo de uma vez e você revisa no fim):

```
Leia AGENTS.md e CONSTITUICAO.md.
Objetivo do projeto: <3 frases do C1>.
Proponha, em até 20 linhas e sem criar arquivos:
1) a estrutura de pastas; 2) o harness mínimo; 3) o primeiro V-xx de Discovery
ou a primeira spec, com justificativa. Aguarde meu "ok".
```

### C3. Modelos de arquivos

**AGENTS.md (ponto de partida):**

```
# AGENTS.md - <projeto>

## Projeto
<o que é, em até 5 linhas>. Arquitetura: ARCHITECTURE.md.
Domínio: <front-end | back-end/API | mobile | infraestrutura | dados> (CATALYST.md 3.6).

## Inegociáveis (resumo de CONSTITUICAO.md)
- <artigo 1 em uma linha>
- <artigo 2 em uma linha>

## Proibido
- Ler ou editar .env. Ler dados reais em <pastas>. Rodar <comandos> sem perguntar.

## Como trabalhamos (CATALYST.md)
- Mexe em regra de negócio, dado ou código de produção? Engineering: spec antes
  (mudança pequena ou de operação: spec leve, CATALYST.md 3.5).
- Senão, Discovery em rodadas: código + teste + 1 linha no Log de rodadas.
- Commit e push: <do humano | do agente>. Do humano: só o fechar propõe a mensagem, no formato do CATALYST.md 3.3, e para.
- Modelo: a sessão fica no N1; skills N2/N3 fixam o próprio modelo (como subagente, se a ferramenta exigir).

## Comandos
- Todos os testes: <comando>. Teste específico: <comando>.

## Economia de contexto
- Leia por seção; nunca leia arquivos grandes inteiros. Saídas de comando curtas.

## Skills
- Procedimentos em .agents/skills/ (a ferramenta já carrega nome e descrição de cada
  uma). Só o humano dispara: abrir, prototipo, aprovar, fechar, spec-nova, spec-plano,
  spec-tarefas, spec-leve, implementar.

## Estado do trabalho
- specs/<NNN>-<nome>/discovery.md, seção Estado atual.

## Agente em uso
- docs/catalyst/adaptador-<ferramenta>.md
```

**Constituição:** os artigos I a IX (o piso da Catalyst) estão na seção 15 do
`CATALYST.md`. No arquivo do projeto, cada artigo ganha regra, verificação e
exceção. Artigos do seu projeto entram a partir do X.

```
# Constituição - <projeto>

## Art. I - Segredos
Regra: nenhum segredo é lido pelo agente nem escrito em código, teste, log, prompt ou commit.
Verificação: permissão deny para .env + hook de bloqueio + varredura de segredos no harness.
Exceção: nenhuma.

## Art. X - <tema do projeto, ex.: somente leitura nos sistemas de origem>
Regra: <o que é obrigatório ou proibido>.
Verificação: <teste ou checagem objetiva>.
Exceção: <quando é aprovada por quem, ou "nenhuma">.
```

**discovery.md:**

```
# Discovery - <tema>

## Estado atual (<= 15 linhas; atualizado pela skill fechar)
- Última sessão: <data> - <resumo>
- Em andamento: V-xx <tema> (ou nenhum)
- Pendências: <lista curta>
- Próximo passo: <1 linha>

## Decisões V-xx
<!-- Status: PROPOSTO -> EM ANDAMENTO (escopo aceito) -> APROVADO (skill aprovar)
     ou DESCARTADO. Um EM ANDAMENTO por vez. Tema sem artigos da constituição.
     Testes começa vazia. -->
| V-xx | Tema | Status | Testes |
|---|---|---|---|

## Log de rodadas (append-only)
| Data | Rodada | V-xx | Mudança (1 linha) | Arquivos |
|---|---|---|---|---|
```

**SKILL.md (formato aberto Agent Skills):**

```
---
name: ajuste
description: Aplica uma rodada de feedback de Discovery (itens "atual -> esperado")
  com teste de regressão e 1 linha de log por item. Use quando o usuário enviar
  uma rodada de ajustes de tela.
---
Entrada: um item por linha, `atual -> esperado`.
Antes de editar, leia o discovery.md: o V-xx da rodada é o único EM ANDAMENTO (se
não houver exatamente um, pare e pergunte); o número da rodada vem do Log.

Regras fixas da rodada: mude só o V-xx em andamento; dependência nova, pare e
pergunte; teste existente alterado vai para o Log e é avisado; acréscimo não pedido
só se exigido pela constituição, e sempre declarado.

1. Classifique cada item: cosmético, comportamento ou regra/dado.
   Regra/dado: pare esse item e sinalize "Engineering".
2. Localize por busca e leia só a faixa necessária.
3. Edite. Crie teste de regressão para cada item de comportamento.
4. Rode o teste específico; no fim, a suíte da área uma vez.
5. Registre 1 linha por item no Log de rodadas. Não grave (commit).
6. Responda em até 10 linhas: item -> feito/pendente, arquivos, testes, dúvidas.
```

Os campos `name` e `description` são os únicos exigidos pelo formato aberto.
Campos extras de uma ferramenta (modelo, gatilho, dica de argumento) estão no adaptador.

### C4. A primeira semana

| Dia | Foco | Resultado esperado |
|---|---|---|
| 1 | Estrutura, constituição, AGENTS.md, harness, skills | Repositório pronto e primeira sessão registrada |
| 2 a 4 | Rodadas de Discovery ou tarefas de Engineering | V-xx aprovados ou tarefas concluídas com harness verde |
| 5 | Revisão do método | Respostas para: o AGENTS.md cresceu além do orçamento? Alguma regra deveria virar skill? Quantas sessões em N3? Quanto custou cada rodada? Já é hora de cristalizar? |

### C5. Checklist "pronto para começar"

- [ ] Problema, dados sensíveis, "pronto" e riscos escritos (C1)
- [ ] Agente escolhido, adaptador lido, níveis N1-N3 definidos
- [ ] Repositório com `.gitignore` cobrindo segredos, dados e `*.local.*`
- [ ] Permissões: `deny` para segredos e dados reais; commit e push em `ask` (agente grava) ou `deny` (humano grava)
- [ ] Constituição aprovada
- [ ] AGENTS.md com 30 a 60 linhas
- [ ] Harness mínimo rodando com um comando
- [ ] Skills padrão em `.agents/skills/`
- [ ] Primeira spec ou primeiro `discovery.md` criado
- [ ] Rotina diária combinada: ler o Estado atual, trabalhar em rodadas, `fechar` no fim

### C6. Erros comuns de iniciantes

| Erro | Consequência | Em vez disso |
|---|---|---|
| "Faça o sistema todo" num único pedido | O agente inventa requisitos e arquitetura | Spec ou rodadas pequenas, com critério de pronto |
| Uma conversa que nunca termina | Custo cresce a cada volta; o agente esquece o início | Uma sessão por assunto; estado no `discovery.md` |
| Arquivo de regras gigante | Custo fixo alto e regras ignoradas | AGENTS.md curto; procedimentos em skills |
| Aprovar sem ler o diff, ou sem entender | Erros e dívida técnica silenciosos | Ler o diff, pedir explicação (P10), rodar o harness, conferir o relatório de escopo do `implementar` |
| Deixar o agente instalar pacotes à vontade | Risco de segurança e de licença | Pacote novo só com sua aprovação (`CATALYST.md` 7.6) |
| Trabalhar sem commit antes de uma mudança grande | Não dá para voltar atrás | Commit antes; se der errado, reverter (A0) |
| Copiar a mesma regra em vários arquivos | Versões divergentes; o agente segue a errada | Um dono por informação (P8) |
| Usar o modelo mais caro para tudo | A cota acaba antes do trabalho | Níveis N1-N3 |
| Deixar o agente ler segredos ou dados reais | Exposição de dados | `deny` e hooks desde o dia 1 |
| Insistir no mesmo pedido após dois erros | Laço caro e frustrante | Reformular ou subir o nível só para aquele item |
| Pedir ao agente o que um comando faz | Turno desperdiçado | Rodar você mesmo no terminal |
| Harness que não roda todas as suítes de teste | Algo que funcionava quebra sem ninguém perceber | Um comando que roda tudo, com linha de base e inventário estrutural (`CATALYST.md` 3.4) |
| Fazer uma mudança "pequena" sem plano nem tarefas registrados | Ninguém sabe depois como e por que a mudança foi feita | Spec leve: um arquivo com decisões, plano e tarefas (`CATALYST.md` 3.5) |
| Manter arquivos de instrução de várias ferramentas | Leitura duplicada ou instrução antiga com precedência | Um AGENTS.md; configuração por ferramenta só no adaptador (13.3) |
| Seguir caminhos de Linux no Windows | Configuração do usuário no lugar errado | No Windows, a configuração do usuário costuma ficar em `%APPDATA%\<ferramenta>\` (confira no adaptador) |
| Confiar em ferramentas de varredura com acentos no Windows | Segredo em arquivo com acento pode passar sem ser detectado | Forçar UTF-8 no harness e provar cada checagem com um caso plantado |
| Usar um modo da ferramenta que ignora as permissões | Todas as proteções do projeto deixam de valer | Modos assim são proibidos (constituição, Art. IV) |
| Negar só `rm` para impedir o agente de apagar | No Windows, `del`, `erase`, `rd`, `rmdir` e `Remove-Item` continuam livres | Negue todos e prove com sonda num alvo inexistente, em sessão nova |
| Marcar o V-xx APROVADO ao aceitar o escopo | Aprovação do resultado vira formalidade | EM ANDAMENTO no início; APROVADO só pela skill `aprovar`, no fim |
| Pedir o protótipo do V-xx "já preparado" para os próximos | Escopo cresce sem ninguém decidir | Escopo negativo no pedido: os PROPOSTOS não entram |
| Integrar o PR com o registro da spec ou o Estado atual desatualizado | A trilha de auditoria conta uma história falsa | `fechar` (ou a seção 7) por último; checklist do PR todo marcado |

### C7. Biblioteca de pedidos

Pedidos testados no projeto de referência: um por passo do C2 e, no fim, os do
Discovery e da spec leve de operação. Troque N1, N2 e N3
pelos nomes do seu adaptador e confira o modelo ativo antes de enviar. Cada pedido tem
as 5 partes do A9. A versão real, com o que a revisão humana encontrou em cada passo,
está em `docs/pedidos/` do catalyst-backtester.

**C2.3, constituição (N3):**
```
Objetivo: redigir a constituição do projeto.
Leia CATALYST.md seção 15 (só essa seção) e docs/c1-decisoes.md.
Crie CONSTITUICAO.md na raiz com: Status RASCUNHO e data; artigos I a IX da
seção 15, adaptados a este projeto; artigos a partir do X para os riscos do C1.
Cada artigo com Regra, Verificação (teste ou checagem objetiva) e Exceção.
Restrições: até ~100 linhas; não crie nem altere nenhum outro arquivo.
Resposta: em até 10 linhas, os artigos e as dúvidas que tiver.
```

**Correção pontual depois da revisão (N1):**
```
Em CONSTITUICAO.md, faça só estas mudanças: 1. <...> 2. <...>
Não altere mais nada. Responda em até 3 linhas.
```

**C2.4, AGENTS.md (N2):**
```
Objetivo: criar o AGENTS.md do projeto.
Leia docs/c1-decisoes.md, CONSTITUICAO.md e o modelo de AGENTS.md do letramento C3.
Crie AGENTS.md na raiz seguindo o modelo, com 1 linha por artigo que o agente
precisa lembrar sempre e <a definir> onde o comando ainda não existe.
Restrições: entre 30 e 60 linhas; aponte para os outros arquivos, não copie;
não crie nem altere outros arquivos.
Resposta: em até 5 linhas, o número de linhas e o que ficou de fora.
```

**C2.5, harness mínimo (N2):**
```
Objetivo: criar o ambiente e o harness mínimo (CATALYST.md 3.4).
Leia AGENTS.md e CONSTITUICAO.md (Art. I, V, VII e os artigos verificáveis).
1. Proponha, SEM instalar, as versões exatas das dependências. Aguarde meu "ok".
2. Depois do ok: crie o ambiente, instale e gere o lock com as transitivas.
3. Crie um comando único que roda, em ordem: lint, formatação, segredos,
   vulnerabilidades e testes, parando no primeiro erro.
4. Crie o teste de fumaça e os testes dos artigos verificáveis.
5. Prove que cada checagem falha com um caso plantado, sem deixá-lo no projeto.
Restrições: não altere AGENTS.md nem CONSTITUICAO.md; não faça commit.
Resposta: em até 10 linhas, o resultado do harness e as lacunas.
```

**C2.6, skills (N2):**
```
Objetivo: criar as skills padrão (CATALYST.md 3.3).
Leia CATALYST.md 3.3 e 6.4, o modelo de SKILL.md do letramento C3 e a seção de
skills do adaptador.
Crie .agents/skills/<nome>/SKILL.md para cada procedimento da tabela 3.3, com o
modelo do nível fixado e "quem dispara" configurado conforme a tabela.
Restrições: cada SKILL.md com até ~25 linhas; não altere outros arquivos.
Resposta: em até 10 linhas, a lista de skills com o modelo de cada uma.
```

**Aceite de risco (spec leve, N2 para redigir):**
```
Objetivo: redigir uma spec leve (CATALYST.md 3.5) para o aceite de risco de
<item>, que está vermelho no harness sem correção disponível.
Inclua: escopo da exposição; ignorar só este item; critério que prova que, sem a
exceção, o item volta a aparecer; teste que fica vermelho na data de reavaliação;
condição de saída; proteção da porta de entrada real do risco.
Restrições: até ~80 linhas; só redija, não execute nada ainda.
Resposta: em até 5 linhas.
```

**Discovery: abrir o próximo V-xx (pela skill, N1):** numa branch nova a partir da
principal atualizada:
```
/abrir V-xx
```
Confira no `git diff` o status e o Estado atual antes de seguir.

**Discovery: primeiro protótipo de um V-xx (pela skill, N2, em dois disparos):**
```
/prototipo V-xx <decisões: números, regras e o que a tela mostra, numa linha>
```
A skill grava as decisões e um plano curto em `specs/<funcionalidade>/planos/<V-xx>.md`
e para. Leia o plano com cuidado: é ali que aparecem as ambiguidades (no projeto de
referência, a definição de drawdown estava errada no plano e foi corrigida com um
caso de teste calculado à mão). Ajuste o arquivo e escreva nele
`Plano: APROVADO - <nome>, <data>`. Depois:
```
/prototipo V-xx executar
```

**Primeiro protótipo sem a skill** (ferramenta sem skills ou sem troca de modelo;
pedido avulso, troque o modelo para o N2 antes):
```
Objetivo: criar o protótipo inicial do V-xx (Discovery; CATALYST.md 3.1).
Escopo: SÓ o V-xx, que está EM ANDAMENTO no discovery.md. Os PROPOSTOS
não entram, nem ficam "preparados" (<o que seria deles>).
Leia AGENTS.md, a linha do V-xx no discovery.md e os artigos da
constituição que tocam a tela e os dados.
O que o protótipo faz (decidido): <números e regras que você decidiu>.
Lógica separada da tela.
Passo 1, plano: antes de escrever código, proponha em até 10 linhas os
arquivos, a abordagem e os testes. Aguarde meu "ok".
Passo 2, depois do ok: testes antes da lógica, depois o código, o harness
e 1 linha no Log de rodadas (R-00, V-xx, "protótipo inicial", arquivos).
Restrições: nada no código de produção; nenhuma dependência nova; no
discovery.md, só a linha do Log; não faça commit.
Resposta do passo 2: em até 10 linhas, arquivos, harness e o comando
para abrir o protótipo.
```

**Discovery: rodada (N1, pela skill):**
```
/ajuste
1. <atual> -> <esperado>
2. <atual> -> <esperado>
```
Escreva o atual como você o vê na tela e os nomes exatamente como aparecem. Não
precisa dizer o V-xx nem repetir as regras: a skill cuida disso.

**Discovery: aceitar o resultado (pela skill) e fechar:**
```
/aprovar V-xx
```
Depois `/fechar`, confira no `git diff` se o Estado atual e a tabela Decisões V-xx
dizem a mesma coisa, e só então grave.

**Spec leve de operação (pela skill, N2):** tudo na mesma linha do comando, porque a
skill pode rodar fora da conversa e só recebe o argumento:
```
/spec-leve Mudança de operação "<nome>", em specs/ops/<nome>/spec.md. Decisões: D1: <...>. D2: <...>. Leia antes: <só as seções e arquivos que a mudança toca>. Restrições: até ~60 linhas. Resposta: em até 5 linhas.
```
A skill confere a branch, lê a 3.5, confere os limites, redige com Status RASCUNHO e
para. Você aprova à mão (Status APROVADA, nome e data) e executa:
```
/implementar specs/ops/<nome>
```
Ele termina com guardrails e conferência de escopo, preenche a seção 7 e conclui a
spec (ou deixa APROVADA se faltar prova sua). Depois, `/fechar` e grave.
Se a mudança mexe em permissão, prove o bloqueio numa sessão nova, com sondas em
alvos inexistentes, antes de concluir.

---

## Parte D: Glossário do letramento

Termos gerais sobre agentes. Os termos da metodologia (Discovery, Engineering,
V-xx, rodada, cristalização etc.) estão na seção 11 do `CATALYST.md`.

| Termo | Definição |
|---|---|
| **Agente** | Modelo de linguagem com ferramentas e um laço de trabalho: lê, decide, age e observa até concluir |
| **Agente de código** | Agente que atua dentro de um repositório, pelo terminal ou pelo editor |
| **LLM** | Large Language Model, o modelo de linguagem que gera o texto e as decisões do agente |
| **Prompt** | O pedido ou instrução enviado ao modelo |
| **Prompt de sistema** | Instruções internas da ferramenta, enviadas em toda volta, que o usuário não vê |
| **Token** | Unidade de texto (3 a 4 caracteres em média) usada para medir contexto e custo |
| **Janela de contexto** | Quantidade máxima de tokens que o modelo enxerga de uma vez |
| **Contexto** | Tudo o que o modelo recebe numa volta: instruções, regras, histórico, arquivos lidos e saídas de comandos |
| **Volta (turno)** | Uma chamada ao modelo dentro do laço do agente |
| **Sessão** | Uma conversa com o agente; termina ao limpar ou fechar |
| **Compactação** | Troca do histórico por um resumo para liberar contexto |
| **Cache de prompt** | Reaproveitamento de partes repetidas do contexto, que barateia mas não zera o custo |
| **Cota** | Limite de consumo do plano contratado |
| **Modelo de fronteira** | Modelo mais capaz e mais caro disponível (nível N3) |
| **Raciocínio (reasoning)** | Etapa em que o modelo "pensa" antes de responder; consome tokens de saída |
| **Alucinação** | Resposta falsa dada com confiança: função, arquivo ou resultado inexistente |
| **Ferramenta (tool)** | Ação que o agente pode executar: ler, buscar, editar, rodar comando, consultar a web |
| **Permissão** | Regra allow / ask / deny que libera, confirma ou proíbe uma ação |
| **Modo de aprovação** | Quanto o agente pode fazer sem pedir confirmação |
| **Regra** | Instrução sempre carregada (AGENTS.md) |
| **Skill** | Procedimento em formato aberto (SKILL.md), carregado só quando é invocado |
| **Hook** | Script executado pela ferramenta em eventos do laço, fora do modelo |
| **Subagente** | Agente auxiliar com contexto próprio, usado para delegar pesquisa ou revisão |
| **MCP** | Model Context Protocol: padrão para conectar o agente a ferramentas e sistemas externos |
| **Injeção de instruções** | Instrução maliciosa escondida em conteúdo lido pelo agente (arquivo, página, ticket) |
| **Diff** | Diferença entre a versão anterior e a nova de um arquivo |
| **Repositório** | Pasta do projeto com todo o histórico de mudanças (git) |
| **Commit** | Registro de um conjunto de mudanças no git |
| **Branch** | Linha de trabalho separada no git |
| **PR (pull request)** | Pedido para juntar uma branch à principal, com revisão humana e harness |
| **Reverter (revert)** | Desfazer um commit, criando um novo registro |
| **Terminal** | Janela de comandos de texto onde se rodam git, testes e o próprio agente |
| **Sandbox** | Ambiente isolado, sem dados reais, onde o agente pode experimentar com segurança |
| **IaC (infraestrutura como código)** | Infraestrutura de nuvem descrita em arquivos versionados, revisados como código |
| **Integração contínua (CI)** | Execução automática do harness a cada mudança enviada ao repositório |
| **Adaptador** | Documento que traduz a Catalyst para uma ferramenta específica |
| **Arquivo de lock** | Arquivo com as versões exatas de todas as dependências, inclusive as transitivas, para o ambiente ser reproduzível |
| **Dependência transitiva** | Pacote que entra no projeto porque outro pacote depende dele, sem você instalá-lo diretamente |

---

*Catalyst Method © 2026 Ricardo Vieira Soares. Licenciado sob a [Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br).*
