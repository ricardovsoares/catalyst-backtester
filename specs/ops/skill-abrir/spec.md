# Spec leve: skill abrir
> Status: CONCLUÍDA | Aprovação: Ricardo V Soares, 29/12/2026 | Origem: pedido de Ricardo em 2026-12-29.

## 1. Objetivo
Criar a skill `abrir`, que registra a abertura de um V-xx cujo escopo o humano aceitou:
status na tabela Decisões V-xx e Estado atual coerentes, sem edição manual.

## 2. Decisões
- D1: nova `.agents/skills/abrir/SKILL.md`: `triggers: [user]`, `model: swe-2-1-high` (N1),
  `argument-hint: "<V-xx>"`.
- D2: antes de editar, para e avisa se: está na `main`; o V-xx não existe ou não está
  PROPOSTO; outro está EM ANDAMENTO; ou abrir passaria do Timebox (hora de cristalizar).
  Contam no Timebox os APROVADOS e os DESCARTADOS com linha no Log, mais o que se quer abrir.
- D3: muda o V-xx para EM ANDAMENTO e reescreve o Estado atual: Última sessão (`<data> -
  <V-xx> aberto`), Em andamento (`<V-xx>, escopo aceito pelo humano em <data>`), Pendências
  (primeiro protótipo, R-00) e Próximo passo (plano do R-00). Mantém Timebox e Feito; tira só
  pendências comprovadamente resolvidas; na dúvida, mantém e avisa.
- D4: não cria protótipo, não escreve código, não faz commit; mostra o diff do
  `discovery.md` e para.
- D5: `AGENTS.md`: `abrir` entra na lista "Só o humano dispara".
- D6: Estado atual com um escritor por momento: `abrir` na abertura, `fechar` no fim da
  sessão. `fechar` não se diz a única, então não muda; mudam o título da seção no
  `discovery.md` e a linha "é do `fechar`" da `aprovar`.
- D7: diverge do `CATALYST.md` 3.1 ("nenhuma skill faz isso") e 3.3 ("um dono só"). A decisão
  segue humana, pois só ele dispara. O agente não edita o método: o ajuste lá é do humano.

## 3. Critérios de aceite
- CA1: a skill existe com o cabeçalho de D1 e confere a branch no passo 1.
- CA2: ela traz as paradas de D2, todas antes da edição, e a regra de contagem do Timebox.
- CA3: ela traz os campos de D3, o que se mantém e as proibições de D4.
- CA4: `AGENTS.md` lista `abrir`; `discovery.md` e `aprovar` refletem D6.
- CA5: testes cobrem CA1 a CA4; harness verde, sem afrouxar teste existente.
- CA6 provado pelo humano em sessão nova (2026-12-29): /abrir V-01 parou sem editar.

## 4. Checagem da constituição
| Art. | Afetado? | Por quê |
|---|---|---|
| I, II, III, V, VI | Não | sem segredo, dado pessoal, snapshot, pacote ou execução de backtest |
| IV Privilégio mínimo | Sim | só o humano dispara; nenhuma permissão nova; commit segue do humano |
| VII Teste como contrato | Sim | testes novos antes da skill; nenhum existente muda |
| VIII Rastreabilidade | Sim | abertura do V-xx fica datada no `discovery.md` |
| IX Conteúdo externo | Não | nada externo é lido |
| X, XI, XII, XIII, XIV | Não | não toca corretora, estratégia, dados, `.parquet` nem saídas |

## 5. Plano
Arquivos: `.agents/skills/abrir/SKILL.md` e `tests/test_skill_abrir.py` (novos); `AGENTS.md`,
`.agents/skills/aprovar/SKILL.md` e título do Estado atual em `specs/001-backtester/discovery.md`.
Alternativa descartada: abrir pela `fechar`; misturaria abertura e fim de sessão.
Riscos: os testes conferem o texto da skill, não o comportamento (mitigado por CA6 e pelo diff);
a divergência de D7 dura até o humano ajustar o método.

## 6. Tarefas
- [x] T1: criar `tests/test_skill_abrir.py` (CA1 a CA4) e vê-lo falhar.
- [x] T2: criar a skill `abrir` (D1 a D4).
- [x] T3: atualizar `AGENTS.md`, `aprovar` e o título no `discovery.md` (D5, D6).
- [x] T4: `verificar-guardrails`, `ruff check .` e harness verde; preencher a seção 7.

## 7. Registro
Commits: do humano | Conclusão: 2026-12-29 | CA6: provado em sessão nova | Desvios: nenhum.
- Execução em 2026-12-29: testes CA1 a CA4 criados antes da skill e vistos falhar; skill reconhecida por `devin skills show abrir`; harness verde (66 passed).
