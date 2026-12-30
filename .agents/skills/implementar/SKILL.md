---
name: implementar
description: Executa as tasks aprovadas de uma spec, completa ou leve, com teste que
  falha, código mínimo e harness. Use em Engineering depois que o humano aprovar as tasks.
argument-hint: "<pasta da spec> [tasks]"
model: claude-sonnet-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Confirme no arquivo que as tasks estão aprovadas por um humano; se não, pare. Na
   spec leve, exija `Status: APROVADA` com nome e data.
3. Siga a ordem de dependência, uma task por vez.
4. Escreva o teste e veja-o falhar pelo motivo certo:
   `python -m pytest tests/<arquivo>.py::<nome_do_teste>`.
5. Escreva o código mínimo para o teste passar e rode-o de novo.
6. Marque a task como concluída só com o teste verde.
7. No fim, rode `ruff check .`, `ruff format .` e `python tools/harness.py`.
   Vermelho: corrija o código, nunca o teste; se persistir, pare e relate.
8. Siga os passos de `.agents/skills/verificar-guardrails/SKILL.md`.
9. Confira o escopo, comparando o diff (`git status` e `git diff HEAD`, com os
   arquivos novos) com a spec e as tasks: algo faltando, algo fora do escopo, regra
   sem teste, teste apagado, pulado ou afrouxado.
10. Na spec leve, com todas as tasks concluídas, o harness verde e nenhuma violação,
    preencha a seção 7 e mude o Status para CONCLUÍDA; mantenha APROVADA se houver
    prova humana pendente. Uma violação mantém APROVADA.
11. Responda em até 10 linhas, no mesmo relatório: tasks feitas/pendentes, arquivos,
    harness, violações da `verificar-guardrails` com arquivo:linha, desvios da spec e
    dúvidas. Harness vermelho ou violação: entrega bloqueada. Se não, indique o
    `/fechar` como próximo passo.

Não faz:
- Não altera spec sem aprovação, salvo as marcas das tasks, a seção 7 e o Status da
  spec leve: se ela estiver errada ou incompleta, pare.
- Não apaga, pula nem afrouxa teste; não edita snapshots.
- Não instala pacote sem confirmação humana.
- Não faz commit nem push.
