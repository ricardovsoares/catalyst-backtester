# Spec leve: lote 3 do método (v0.4)
> Status: CONCLUÍDA | Aprovação: Ricardo V. Soares, 30/12/2026 | Origem: mudança de operação pedida pelo humano.

## 1. Objetivo
Trazer para o projeto o lote 3 do CATALYST.md v0.4 (commit 46384b4 do catalyst-method), que
devolve ao método o que a seção 7 de `skills-subagente` e de `skills-ajustes` listava.

## 2. Decisões
- D1: o lote 3 entra em `CATALYST.md`, `docs/catalyst/adaptador-devin.md` e
  `docs/catalyst/letramento.md`.
- D2: a linha "Versão do método" do `AGENTS.md` passa a citar o commit 46384b4.
- D3: as edições já estão no diff da branch `ops-metodo-lote3`; a execução só confere e
  registra, sem reescrever os documentos nem mudar testes.

## 3. Critérios de aceite
- CA1: o `AGENTS.md` muda só a linha "Versão do método", agora com 46384b4.
- CA2: `CATALYST.md` traz `abrir` e `prototipo`; `spec-leve` só redige e `implementar`
  executa; sem a skill `verificar`; só `fechar` grava ou propõe commit; toda skill que
  escreve confere a branch; skills N2/N3 como subagente (3.1, 3.3, 3.5, 6.4, 12, 13.2).
- CA3: o adaptador registra `subagent: true`, denies valendo no subagente e o teste de
  aceite revisto; o letramento traz os pedidos com `/abrir`, `/prototipo`, `/spec-leve` e
  `/implementar`.
- CA4: `git diff --stat main` mostra só os 4 arquivos de D1 e D2, esta spec e o Estado atual
  em `specs/001-backtester/discovery.md`; nenhum arquivo de `tests/` mudou.
- CA5: harness verde (inclui `test_ca4_versao_do_metodo_registrada_em_spec`) e
  `ruff check .` sem achados.

## 4. Checagem da constituição
| Artigo | Afetado? | Por quê |
|---|---|---|
| I, II (segredos, dados pessoais) | Não | Só documentação do método |
| III, XII, XIII (dados, manifesto, termos) | Não | Nenhum dado nem fonte |
| IV (privilégio mínimo) | Não | Nenhuma permissão muda |
| V, VI (dependências, reprodutibilidade) | Não | Nada instalado; versão do método fixada por commit |
| VII (teste como contrato) | Sim | Testes intocados; harness precisa ficar verde |
| VIII (aprovação, rastreabilidade) | Sim | Esta spec registra a mudança e exige aprovação humana |
| IX (conteúdo externo) | Sim | O texto trazido do método é conferido como dado |
| X, XI, XIV (ordens, look-ahead, aviso) | Não | Nenhum código de produção |

## 5. Plano
- Arquivos: os de D1 e D2 (já editados) e esta spec. Sem código e sem teste novo: o CA4 de
  `tests/test_skills_lote2.py` já cobre o registro do commit.
- Alternativa descartada: citar o commit na spec `skills-ajustes`, já CONCLUÍDA (mistura
  mudanças e reescreve registro fechado).
- Risco: a conferência é contra o diff e as seções 7, não contra o repositório do método.

## 6. Tarefas
- [x] T1: conferir CA1 e CA4 no diff.
- [x] T2: conferir CA2 e CA3, item a item, contra as seções 7 de `skills-subagente` e de
  `skills-ajustes`; divergência vira desvio na seção 7, sem editar os documentos (D3).
- [x] T3: harness verde, `ruff check .`, `verificar-guardrails` e conferência de escopo.

## 7. Registro
Commits: a cargo do humano | Conclusão: 30/12/2026 | Desvios: 1 (abaixo)
- CA1 a CA5 conferidos. Harness verde (109 testes), `ruff check .` sem achados, `ruff format`
  sem mudança, `verificar-guardrails` sem violação; `tests/` sem diff.
- Desvio: a seção 7 de `skills-subagente` pede o adaptador nas seções 2, 6 e 7; o lote 3 mudou
  a 2 e a 7 (e a 8), não a 6 (Subagentes). `subagent: true` e D6 estão registrados na 2 e na 7.
