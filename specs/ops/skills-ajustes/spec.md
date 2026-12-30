# Spec leve: ajustes nas skills e skill prototipo
> Status: CONCLUÍDA | Aprovação: Ricardo V. Soares, 30/12/2026 | Origem: mudança de operação pedida pelo humano.

## 1. Objetivo
Juntar a verificação ao `implementar`, proteger a `main` nas skills `spec-*`, tirar falsas
pendências do Estado atual e criar a skill do primeiro protótipo de um V-xx (CATALYST.md 3.1).

## 2. Decisões
- D1: a skill `verificar` é excluída. `implementar` termina com `verificar-guardrails` e a
  conferência de escopo (diff x spec: algo faltando, fora do escopo, regra sem teste, teste
  apagado, pulado ou afrouxado), no mesmo relatório.
- D2: `spec-nova`, `spec-plano` e `spec-tarefas` conferem a branch antes de tudo e param na `main`.
- D3: `fechar` não lista como pendência o commit, o PR nem o merge da própria sessão; o Estado
  atual descreve o estado depois da integração.
- D4: nova skill `prototipo`: `triggers: [user]`, `model: claude-sonnet-5-6-medium`,
  `subagent: true`, `argument-hint: "<V-xx> <decisões> | <V-xx> executar"`.
  - Plano: confere que não está na `main`, que o V-xx está EM ANDAMENTO e que não há R-00 dele
    no Log; grava em `specs/001-backtester/planos/<V-xx>.md` as decisões recebidas e um plano
    curto (arquivos, abordagem, testes, um caso calculado à mão), com escopo negativo (só o
    V-xx; os PROPOSTOS não entram nem ficam preparados), lógica separada da tela e nenhuma
    dependência nova; para sem escrever código.
  - Executar: exige no arquivo a linha `Plano: APROVADO - <nome>, <data>`, escrita pelo humano,
    senão para; testes antes da lógica, código, harness, 1 linha R-00 no Log; não grava;
    responde com os números do protótipo e o comando do painel; indica `/ajuste` e, no fim,
    `/fechar`.
- D5: `abrir` indica `/prototipo <V-xx> <decisões>` como próximo passo.
- D6: `AGENTS.md` e os testes das skills alteradas são ajustados; teste existente alterado vai
  para a seção 7.

## 3. Critérios de aceite
- CA1: não existe `.agents/skills/verificar/`; `implementar` cita `verificar-guardrails`, traz os
  itens de D1, não indica `verificar` e termina no `/fechar`.
- CA2: o passo 1 de `spec-nova`, `spec-plano` e `spec-tarefas` tem `git branch --show-current`,
  `main` e "pare e avise".
- CA3: `fechar` cita commit, PR e merge como não pendências e "depois da integração".
- CA4: `prototipo` tem o cabeçalho de D4, `$ARGUMENTS`, a parada por falta de entrada e as
  regras dos dois modos.
- CA5: `abrir` cita `/prototipo <V-xx> <decisões>`.
- CA6: `AGENTS.md` cita `prototipo` na linha "Só o humano dispara" e na linha do `subagent: true`.
- CA7: harness verde; teste existente só muda nos pontos do Plano.

## 4. Checagem da constituição
| Art. | Afetado? | Por quê |
|---|---|---|
| I, II, III, V, VI | Não | sem segredo, dado pessoal, snapshot, pacote ou execução de backtest |
| IV Privilégio mínimo | Não | `permissions` não mudam; apagar segue negado ao agente |
| VII Teste como contrato | Sim | 3 ajustes em teste existente, 1 caso a menos; pede esta aprovação |
| VIII Aprovação e rastreabilidade | Sim | a aprovação do plano é linha escrita pelo humano (D4) |
| IX, X, XII, XIII | Não | não toca conteúdo externo, corretora, dados nem `.parquet` |
| XI, XIV | Não | nenhum código de estratégia ou tela; o protótipo futuro segue a constituição |

## 5. Plano
Arquivos: `tests/test_skills_ajustes.py` (novo); skills `implementar`, `spec-nova`, `spec-plano`,
`spec-tarefas`, `fechar`, `abrir`, `prototipo` (nova); exclusão de `verificar`; `AGENTS.md`.
No `implementar`, a conferência vem antes de marcar CONCLUÍDA; violação mantém APROVADA.
Testes existentes: `test_skills_subagente.py` (`NA_CONVERSA` perde `verificar`; `SUBAGENTES`
ganha `prototipo`; o fim do `implementar` exige `verificar-guardrails` no lugar de `verificar`);
`test_skills_lote2.py` (frases do CA3 passam a "depois da integração").
Alternativa descartada: manter `verificar` como apelido; duplica a regra.
Riscos: `implementar` revisa o próprio diff (o humano ainda lê o diff antes do commit); os testes
conferem texto, não comportamento. `CATALYST.md` e `docs/catalyst/` ainda citam `verificar`.

## 6. Tarefas
- [x] T1: criar `tests/test_skills_ajustes.py` (CA1 a CA6), vê-lo falhar e ajustar os testes
  existentes listados no Plano.
- [x] T2 (humano): apagar a pasta `.agents/skills/verificar/`.
- [x] T3: alterar `implementar`, `spec-nova`, `spec-plano`, `spec-tarefas`, `fechar` e `abrir`.
- [x] T4: criar `.agents/skills/prototipo/SKILL.md` e ajustar `AGENTS.md`.
- [x] T5: harness verde, `ruff check .` e `verificar-guardrails`; preencher a seção 7.

## 7. Registro
Commits: a cargo do humano | Conclusão: 30/12/2026 | Desvios: nenhum
- Verificação: harness verde (109 testes), `ruff check .` sem achados, `verificar-guardrails` sem violação.
- Testes existentes alterados: `test_skills_subagente.py` (`NA_CONVERSA` sem `verificar`;
  `SUBAGENTES` com `prototipo`; fim do `implementar` exige `verificar-guardrails`);
  `test_skills_lote2.py` (CA3 com "depois da integração").
- O método precisa receber: CATALYST.md 3.3 e 3.4/3.5 (sem `verificar`; skill `prototipo`;
  branch nas `spec-*`; regra do Estado atual) e adaptador, seção 2.
