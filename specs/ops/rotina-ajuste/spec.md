# Spec leve: rotina das rodadas e arquivos temporários
> Status: CONCLUÍDA | Aprovação: Ricardo V Soares, 23/12/2026 | Origem: pedido de Ricardo em 2026-12-23.

## 1. Objetivo
Encurtar o pedido de cada rodada de ajustes, com as regras fixas morando na skill
`ajuste`, e manter os arquivos temporários dentro do projeto, em um lugar só.

## 2. Decisões
- D1: a skill `ajuste` aceita itens no formato curto `atual -> esperado`, um por
  linha, sem as palavras Atual e Esperado.
- D2: a skill descobre o V-xx (o único EM ANDAMENTO no `discovery.md`) e o número
  da próxima rodada (pelo Log de rodadas); sem exatamente um V-xx EM ANDAMENTO,
  para e pergunta.
- D3: regras fixas da rodada moram na skill: só o V-xx em andamento; dependência
  nova para e pergunta (Art. V); teste existente alterado vai para o Log e é
  avisado; acréscimo não pedido só se exigido pela constituição, sempre declarado.
- D4: temporários só em `tmp/` na raiz, fora do Git (`.gitignore`); nada é criado
  fora da pasta do projeto; o pytest usa `tmp/pytest` como pasta temporária.
- D5: o agente não apaga arquivos: o deny cobre rm e os comandos de apagar
  do Windows (del, erase, rd, rmdir, Remove-Item); a limpeza de tmp/ é do humano.
- D6: `AGENTS.md` ganha 1 linha com as regras de D4 e D5.

## 3. Critérios de aceite
- CA1: `tmp/` está no `.gitignore` e `git ls-files tmp` não retorna nada.
- CA2: a configuração do pytest aponta a pasta temporária para `tmp/pytest` e o
  cache para dentro de `tmp/`, mesmo sem `tmp/` existir antes da execução.
- CA3: o harness entrega aos subprocessos `TEMP`, `TMP`, `TMPDIR` e o cache do
  pip-audit apontando para dentro de `tmp/`.
- CA4: a skill `ajuste` contém as regras de D1, D2 e D3.
- CA5: `.devin/config.json` mantém `Exec(rm)` e acrescenta `Exec(del)`,
  `Exec(erase)`, `Exec(rd)`, `Exec(rmdir)` e `Exec(Remove-Item)` em `deny`.
- CA6: `AGENTS.md` tem 1 linha que cita `tmp/` e que o agente não apaga arquivos.
- CA7: harness completo verde, sem teste existente alterado.

## 4. Checagem da constituição
| Art. | Afetado? | Por quê |
|---|---|---|
| I Segredos | Não | nenhum segredo envolvido |
| II Dados pessoais | Não | sem dados pessoais |
| III Integridade de dados | Não | não toca snapshot nem dado real |
| IV Privilégio mínimo | Sim | D5 restringe o agente; nenhuma permissão nova |
| V Dependências | Sim | D3 leva a regra para a skill; nenhum pacote novo |
| VI Reprodutibilidade | Não | não muda execução de backtest |
| VII Teste como contrato | Sim | só teste novo; D3 manda registrar e avisar alteração |
| VIII Rastreabilidade | Sim | esta spec é a referência; rodada aponta o V-xx |
| IX Conteúdo externo | Não | nenhuma instrução externa seguida |
| X Ordens reais | Não | não abre nenhuma conexão |
| XI Look-ahead | Não | não toca estratégia |
| XII Contrato de dados | Não | não toca dados |
| XIII Termos da fonte | Não | nenhum `.parquet` |
| XIV Aviso de simulação | Não | não toca saídas |

## 5. Plano
Arquivos: `.agents/skills/ajuste/SKILL.md`, `AGENTS.md`, `.gitignore`, `pytest.ini`
e `conftest.py` (novos, na raiz), `tools/harness.py`, `tests/test_rotina.py` (novo).
- pytest: `conftest.py` cria `tmp/` e ancora os caminhos na raiz; `--ignore=tmp`
  impede a coleta de testes dentro de `tmp/`.
- harness: redireciona os temporários (CA3), pois o pip-audit usa a pasta do sistema.
Alternativa descartada: script de limpeza para o agente — D5 deixa a limpeza ao humano.
Riscos: o `deny` cobre `rm`, mas não `del` nem `Remove-Item` (neles vale só a regra);
`.py` esquecido em `tmp/` é varrido pelos testes da constituição e pode avermelhar
o harness (limpeza pelo humano). O pytest recria `tmp/pytest` a cada execução.
Limite: arquivos internos da própria ferramenta do agente ficam fora desta regra.

## 6. Tarefas
- [x] T1: escrever `tests/test_rotina.py` (CA1 a CA6) e vê-lo falhar no que falta
  (CA5 já passa hoje).
- [x] T2: configurar `.gitignore`, `pytest.ini`, `conftest.py` e o harness (CA1 a CA3).
- [x] T3: atualizar a skill `ajuste` com D1 a D3 (CA4).
- [x] T4: acrescentar a linha de D4 e D5 no `AGENTS.md` (CA6).
- [x] T5: harness verde (CA7), `verificar-guardrails` e preencher a seção 7.

## 7. Registro
Commits: pendente (sem commit, a pedido) | Conclusão: 2026-12-23 | Desvios:
- Sondas de deny na sessão da execução: só `rm` foi bloqueado; `del`, `erase`, `rd`,
  `rmdir` e `Remove-Item` chegaram ao shell (arquivo inexistente, nada apagado).
  Pendente repetir em sessão nova; até lá, D5 vale só como regra para esses cinco.
- CA5 também mudou (não passava antes, ao contrário do que diz T1); T4 incluiu os
  denies no `.devin/config.json`, e o risco sobre `del` na seção 5 ficou desatualizado.
- O harness também redireciona `PIP_CACHE_DIR` para `tmp/`.
- Fora de `tmp/`, dentro do projeto: `.ruff_cache` e `__pycache__`. Comandos rodados
  fora do harness não têm `TEMP`/`TMP` redirecionados.
