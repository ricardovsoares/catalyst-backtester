# Spec leve: skills no lote 2 da v0.4
> Status: CONCLUÍDA | Aprovação: Ricardo V Soares, 23/12/2026 | Origem: pedido de Ricardo em 2026-12-23.

## 1. Objetivo
Alinhar `aprovar` e `fechar` ao lote 2 da v0.4 do método e registrar as cópias
manuais dos documentos da metodologia do commit e731a49.

## 2. Decisões
- D1: sem spec no projeto, `aprovar` consolida só no `discovery.md`: marca o V-xx
  APROVADO e preenche a coluna Testes; não cria documento novo.
- D2: `aprovar` não propõe commit: termina pedindo o `/fechar`.
- D3: `fechar` não lista o commit da própria sessão como pendência; o Estado atual
  descreve o estado depois do commit proposto.
- D4: registram-se como feitos à mão pelo humano `CATALYST.md`,
  `docs/catalyst/adaptador-devin.md`, `docs/catalyst/letramento.md` (copiados do
  commit e731a49 do catalyst-method) e a linha "Versão do método" do `AGENTS.md`.

## 3. Critérios de aceite
- CA1: `aprovar` mantém a consolidação na spec quando ela existe; sem spec, só
  `discovery.md` recebe status APROVADO e Testes, e a skill proíbe documento novo.
- CA2: `aprovar` não contém instrução de propor commit e seu encerramento pede `/fechar`.
- CA3: `fechar` instrui Estado atual pós-commit e proíbe listar esse commit como pendência.
- CA4: `AGENTS.md` cita o commit e731a49; os arquivos de D4 e a origem manual ficam
  identificados na seção 7, sem alteração deles pelo agente nesta execução.
- CA5: testes cobrem CA1 a CA4; harness completo verde, sem afrouxar teste existente;
  a alteração de `tests/test_commit_humano.py` fica registrada na seção 7.

## 4. Checagem da constituição
| Art. | Afetado? | Por quê |
|---|---|---|
| I Segredos | Não | nenhum segredo envolvido |
| II Dados pessoais | Não | sem dados pessoais |
| III Integridade de dados | Não | não toca snapshot nem dado real |
| IV Privilégio mínimo | Não | nenhuma permissão nova; commit continua do humano |
| V Dependências | Não | nenhum pacote novo |
| VI Reprodutibilidade | Não | não muda execução de backtest |
| VII Teste como contrato | Sim | teste contraditório é atualizado só por esta spec; harness bloqueia |
| VIII Rastreabilidade | Sim | esta spec referencia a mudança e registra a cópia manual |
| IX Conteúdo externo | Não | documentos copiados são registro, não fonte de ordens novas |
| X Ordens reais | Não | não abre conexão |
| XI Look-ahead | Não | não toca estratégia |
| XII Contrato de dados | Não | não toca dados |
| XIII Termos da fonte | Não | nenhum `.parquet` |
| XIV Aviso de simulação | Não | não toca saídas |

## 5. Plano
Arquivos: `.agents/skills/aprovar/SKILL.md`, `.agents/skills/fechar/SKILL.md`,
`tests/test_commit_humano.py`, `tests/test_skills_lote2.py` (novo); D4 só registra
`CATALYST.md`, `docs/catalyst/adaptador-devin.md`, `docs/catalyst/letramento.md` e `AGENTS.md`.
Alternativa descartada: manter a proposta de commit em `aprovar` — duplicaria o dono do Estado atual.
Riscos: Estado atual parecer futuro antes do commit; mitigado pela instrução de D3 e pela revisão do diff.

## 6. Tarefas
- [x] T1: atualizar `tests/test_commit_humano.py` conforme D2 e criar
  `tests/test_skills_lote2.py` (CA1 a CA4); ver os testes novos falharem.
- [x] T2: atualizar `aprovar` com D1 e D2.
- [x] T3: atualizar `fechar` com D3.
- [x] T4: conferir o diff manual de D4 e rodar `verificar-guardrails`.
- [x] T5: harness verde (CA5); preencher a seção 7 e Status CONCLUÍDA.

## 7. Registro
Commits: do humano | Conclusão: 2026-12-23 | Registro e desvios:
- D4, feito à mão pelo humano: cópia de `CATALYST.md`, `docs/catalyst/adaptador-devin.md`
  e `docs/catalyst/letramento.md`, e a linha "Versão do método" do `AGENTS.md`. A
  igualdade com o commit de origem não foi conferida pelo agente (sem acesso ao Git dele).
- Vale o commit e731a49 (D4 e `AGENTS.md`); o 6cf2410 da seção 1 e do CA4 é o anterior.
  O teste do CA4 não fixa o hash: exige que o citado no `AGENTS.md` esteja numa spec de ops.
- `tests/test_commit_humano.py` alterado (D2): `aprovar` saiu do teste que exige propor
  mensagem; "Não faça commit" e a conferência da branch seguem testados nela.
- `aprovar` também passou a dizer que não altera o Estado atual (CATALYST.md 3.3).
