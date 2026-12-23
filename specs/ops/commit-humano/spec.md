# Spec leve: commit e push do humano
> Status: CONCLUÍDA | Aprovação: Ricardo V Soares, 23/12/2026 | Origem: pedido de Ricardo em 2026-12-23.

## 1. Objetivo
Deixar a gravação no Git com o humano: as skills preparam o trabalho e propõem a
mensagem, e não rodam na branch principal (`main`).

## 2. Decisões
- D1: neste projeto, commit e push são do humano; `AGENTS.md` ganha 1 linha
  dizendo isso.
- D2: nenhuma skill faz commit (aprovar, fechar, spec-leve e qualquer outra que hoje grave): deixam o trabalho pronto,
  mostram o resumo do `git status`, propõem a mensagem de commit com `Ref:` e
  `Assistido-por:`, e param.
- D3: essas skills conferem a branch antes de qualquer coisa; na branch principal,
  param e avisam.
- D4: em .devin/config.json, Exec(git commit) e Exec(git push) passam de ask para deny.

## 3. Critérios de aceite
- CA1: `AGENTS.md` tem 1 linha dizendo que commit e push são do humano.
- CA2: `aprovar` e `fechar` não mandam commitar e dizem para não fazer commit.
- CA3: as duas mandam mostrar o resumo do `git status`, propor a mensagem com
  `Ref:` e `Assistido-por:` e parar.
- CA4: nas duas, o passo 1 confere a branch e, se for `main`, para e avisa.
- CA5: harness completo verde, sem teste existente alterado.
- CA6: .devin/config.json tem Exec(git commit) e Exec(git push) em deny, e não em ask;
  testado com sonda inofensiva (ex.: git commit --dry-run), sem gravar nada.

## 4. Checagem da constituição
| Art. | Afetado? | Por quê |
|---|---|---|
| I Segredos | Não | `fechar` mantém a conferência de segredo no diff |
| II Dados pessoais | Não | sem dados pessoais |
| III Integridade de dados | Não | não toca snapshot nem dado real |
| IV Privilégio mínimo | Sim | o agente deixa de gravar; nenhuma permissão nova |
| V Dependências | Não | nenhum pacote novo |
| VI Reprodutibilidade | Não | não muda execução de backtest |
| VII Teste como contrato | Sim | só teste novo; harness vermelho continua bloqueando |
| VIII Rastreabilidade | Sim | a mensagem proposta leva `Ref:` e `Assistido-por:` |
| IX Conteúdo externo | Não | nenhuma instrução externa seguida |
| X Ordens reais | Não | não abre nenhuma conexão |
| XI Look-ahead | Não | não toca estratégia |
| XII Contrato de dados | Não | não toca dados |
| XIII Termos da fonte | Não | `fechar` mantém a conferência de `.parquet` no diff |
| XIV Aviso de simulação | Não | não toca saídas |

## 5. Plano
Arquivos: `AGENTS.md`, `.devin/config.json`, `.agents/skills/aprovar/SKILL.md`,
`.agents/skills/fechar/SKILL.md`, `.agents/skills/spec-leve/SKILL.md` (e qualquer
outra skill que hoje grave), `tests/test_commit_humano.py` (novo).
Junto: ajustar a descrição das skills alteradas e a frase da `ajuste` que diz que o
commit acontece em `aprovar` ou `fechar`.
Riscos: o CATALYST.md 3.5 (passo 5) ainda diz que o agente faz o commit; neste
projeto vale a linha do `AGENTS.md` até a v0.4 tratar disso (backlog #41).

## 6. Tarefas
- [x] T1: escrever `tests/test_commit_humano.py` (CA1 a CA4) e vê-lo falhar.
- [x] T2: atualizar `aprovar`, `fechar` e a frase da `ajuste` (CA2 a CA4).
- [x] T3: acrescentar a linha de D1 no `AGENTS.md` (CA1).
- [x] T4: harness verde (CA5), `verificar-guardrails` e preencher a seção 7.

## 7. Registro
Commits: do humano (D1) | Conclusão: 2026-12-23 | Desvios:
- Sondas na sessão da execução: nenhum deny novo bloqueou (`git commit`, `git push`,
  `del`, `erase`, `rd`, `rmdir`, `Remove-Item`); nada foi gravado, enviado ou apagado.
  CA6 está cumprido no arquivo, mas o efeito falta provar em sessão nova.
- A `spec-leve` recebeu as mesmas regras e testes de `aprovar` e `fechar` (D2 e D3).
- T1 incluiu também o teste do CA6, e T3 a mudança no `config.json` (D4).
- A linha do `AGENTS.md` sobre push com confirmação humana ficou; vale a de D1.
