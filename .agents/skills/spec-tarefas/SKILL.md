---
name: spec-tarefas
description: Gera as tasks de um plan aprovado, na ordem de dependência e com teste
  antes da regra. Use em Engineering depois que o humano aprovar o plan.
argument-hint: "<pasta da spec>"
model: claude-sonnet-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Confirme que o plan está aprovado por um humano; se não, pare.
3. Leia a spec e o plan da pasta indicada.
4. Gere as tasks na pasta da spec, numeradas e na ordem de dependência.
   A task do teste vem sempre antes da task da regra que ele cobre.
5. Em cada task: objetivo, arquivos, regra ou critério de aceite que atende,
   dependências e comando de verificação
   (`python -m pytest tests/<arquivo>.py::<nome_do_teste>`).
6. Termine com a task do harness completo: `python tools/harness.py`.
7. Confira a cobertura: todo critério de aceite tem ao menos uma task de teste.
8. Pare e peça aprovação. Responda em até 10 linhas: arquivo, número de
   tasks, critérios sem cobertura, dúvidas. Indique `implementar` depois da
   aprovação, ou o `/fechar` para encerrar a sessão.

Não faz:
- Não implementa.
- Não altera spec nem plan.
