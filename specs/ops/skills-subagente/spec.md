# Spec leve: skills N2/N3 como subagente
> Status: CONCLUIDA | Aprovação: Ricardo V Soares, 29/12/2026 | Origem: pedido de Ricardo em 2026-12-29.

## 1. Objetivo
Manter a sessão sempre no N1 e gastar N2/N3 só dentro das skills que precisam, em subagente
com contexto próprio. De quebra, separar quem redige (`spec-leve`), quem executa
(`implementar`) e quem propõe o commit (`fechar`).

## 2. Decisões
- D1: a sessão fica no N1. `ajuste`, `fechar`, `abrir`, `verificar` e `verificar-guardrails`
  rodam na conversa. `spec-leve`, `aprovar`, `spec-nova`, `spec-plano`, `spec-tarefas` e
  `implementar` ganham `subagent: true` e mantêm o `model` atual.
- D2: o subagente não vê a conversa: cada skill N2/N3 usa `$ARGUMENTS` e arquivos, e o
  `argument-hint` diz o que passar. Sem argumento, ou se faltar informação: para e diz o que falta.
- D3: `spec-leve` só redige e para. `implementar` executa toda spec aprovada; na leve, confere
  `Status: APROVADA` com nome e data no arquivo, preenche a seção 7 e muda o Status para
  CONCLUÍDA (ou mantém APROVADA, se houver prova humana pendente).
- D4: só `fechar` propõe a mensagem: título `<tipo>: <resumo>` em 1 linha; corpo opcional de até
  3 linhas; por último `Ref: <V-xx ou spec>` e `Assistido-por: <agente>`; e o comando pronto,
  com um `-m` por parte. As outras skills que gravam arquivos terminam indicando o `/fechar`
  (`implementar`: `verificar` e depois `/fechar`; `ajuste`: no fim da sessão).
- D5: `AGENTS.md` ganha 1 linha com D1 e 1 linha com o formato de D4.
- Prova D6 (a) pelo humano em 2026-12-29, sessão nova no N1: /session-stats 100% Claude Sonnet 5.6 Medium na sonda (subagent: true); $ARGUMENTS chegou (teste-123). Sonda apagada pelo humano.
- D6: prova humana em sessão nova, com sonda temporária não commitada (`subagent: true`):
  (a) `/session-stats` mostra o modelo da skill; (b) `git commit --dry-run` e `del` num arquivo
  inexistente são bloqueados no subagente. Sem (b), a mudança não vale.
- D7: `docs/catalyst/` e `CATALYST.md` não mudam aqui; a seção 7 registra o que o método recebe.
- D8 (proposta do agente, a confirmar): `spec-leve` roda fixa no N2 e não dá para trocar o modelo
  no meio. Se a mudança mexe em regra (redação N3), ela para e indica `spec-nova`.
- D9 (proposta do agente, a confirmar): `implementar` grava arquivos, então passa a conferir a
  branch no passo 1, como as demais.

## 3. Critérios de aceite
- CA1: as 6 skills N2/N3 têm `subagent: true` e o `model` de antes; as 5 N1 não têm `subagent`.
- CA2: as 6 têm `$ARGUMENTS` no corpo, `argument-hint` e a parada por falta de entrada.
- CA3: `spec-leve` não traz passos de execução nem mensagem de commit; `implementar` traz as
  regras de D3 e D9; `spec-leve` traz a parada de D8.
- CA4: só `fechar` propõe mensagem, no formato de D4; as demais que gravam citam o `/fechar`.
- CA5: `AGENTS.md` tem exatamente 1 linha para D1 e 1 para o formato do commit.
- CA6: harness verde; teste existente só muda no ponto listado no Plano.
- CA7 (humano): prova de D6, com data e resultado de (a) e (b) na seção 7.

## 4. Checagem da constituição
| Art. | Afetado? | Por quê |
|---|---|---|
| I, II, III, V, VI | Não | sem segredo, dado pessoal, snapshot, pacote ou execução de backtest |
| IV Privilégio mínimo | Sim | subagente ignora `permissions` da skill; depende dos denies do projeto (D6b) |
| VII Teste como contrato | Sim | testes novos antes; 1 existente muda por D3/D4, com esta aprovação |
| VIII Aprovação e rastreabilidade | Sim | aprovação passa a ser lida no arquivo; commit segue do humano |
| IX Conteúdo externo | Não | a doc do Devin foi só consultada |
| X a XIV | Não | não toca corretora, estratégia, dados, `.parquet` nem saídas |

## 5. Plano
Arquivos: `tests/test_skills_subagente.py` (novo); as 6 skills N2/N3; `fechar`, `abrir` e `ajuste`
(só o fim, D4); `AGENTS.md`. `verificar` e `verificar-guardrails` não mudam.
Teste existente alterado: `tests/test_commit_humano.py`, `PROPOEM` perde `spec-leve` (D3, D4).
Alternativa descartada: perfil próprio (`agent:`) por skill; restringe ferramentas, mas cria mais
arquivos. Vira o plano B se (b) falhar.
Riscos: `subagent` é experimental no Devin e pode mudar; a sessão N1 só resume a resposta do
subagente, então o humano aprova lendo o arquivo; os testes conferem texto, não comportamento (CA7).

## 6. Tarefas
- [x] T1: criar a sonda `.agents/skills/sonda/SKILL.md` (`subagent: true`, model N2) e parar. O humano
  faz a prova em sessão nova e apaga a sonda. Se (b) falhar, encerrar sem T2 a T5.
- [x] T2: criar `tests/test_skills_subagente.py` (CA1 a CA5), vê-lo falhar e ajustar `PROPOEM`.
- [x] T3: alterar as 6 skills N2/N3 (D1 a D3, D8, D9).
- [x] T4: alterar `fechar`, `abrir`, `ajuste` e `AGENTS.md` (D4, D5).
- [x] T5: `verificar-guardrails`, `ruff check .` e harness verde; preencher a seção 7.

## 7. Registro
Commits: - | Conclusão: pendente de D6 (a) | Desvios: nenhum
- Prova D6, 29/12/2026: (b) OK, `git commit --dry-run` e `del` bloqueados no subagente da sonda;
  (a) pendente: o humano registra o modelo mostrado em `/session-stats`.
- T2 a T5, 29/12/2026: harness verde (95 testes), `ruff` limpo, guardrails sem violação.
- Teste existente alterado: `PROPOEM` em `tests/test_commit_humano.py` (previsto; confirmado em T2).
- O método precisa receber: CATALYST.md 3.3 e 3.5 (`spec-leve` só redige, `implementar` executa,
  só `fechar` propõe commit), 6.4 (sessão no N1); adaptador, seções 2, 6 e 7 (`subagent: true`, D6).
