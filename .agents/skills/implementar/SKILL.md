---
name: implementar
description: Executa as tasks aprovadas de uma spec com teste que falha, código mínimo
  e harness. Use em Engineering depois que o humano aprovar as tasks.
argument-hint: "<pasta da spec> [tasks]"
model: claude-sonnet-5-6-medium
triggers: [user]
---
1. Confirme que as tasks estão aprovadas por um humano; se não, pare.
2. Siga a ordem de dependência, uma task por vez.
3. Escreva o teste e veja-o falhar pelo motivo certo:
   `python -m pytest tests/<arquivo>.py::<nome_do_teste>`.
4. Escreva o código mínimo para o teste passar e rode-o de novo.
5. Marque a task como concluída só com o teste verde.
6. No fim, rode `ruff check .`, `ruff format .` e `python tools/harness.py`.
   Vermelho: corrija o código, nunca o teste; se persistir, pare e relate.
7. Responda em até 10 linhas: tasks feitas/pendentes, arquivos, harness,
   dúvidas. Indique `verificar` como próximo passo antes do commit.

Não faz:
- Não altera spec sem aprovação: se ela estiver errada ou incompleta, pare.
- Não apaga, pula nem afrouxa teste; não edita snapshots.
- Não instala pacote sem confirmação humana.
