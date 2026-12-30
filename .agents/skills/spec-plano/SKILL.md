---
name: spec-plano
description: Redige o plan técnico de uma spec aprovada, com alternativas e riscos.
  Use em Engineering depois que o humano aprovar a spec.
argument-hint: "<pasta da spec>"
model: claude-opus-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Confirme que a spec está aprovada por um humano; se não, pare.
3. Leia a spec e os artigos de `CONSTITUICAO.md` que ela cita.
4. Localize por busca o código afetado e leia só as faixas necessárias.
5. Redija o plan na pasta da spec: abordagem, alternativas consideradas e
   motivo da escolha, arquivos afetados, dados e contratos, estratégia de
   testes, riscos com mitigação e como desfazer.
6. Mostre como o plan respeita os artigos aplicáveis (ex.: look-ahead, XI).
7. Pacote novo: liste como decisão do humano; não instale.
8. Pare e peça aprovação. Responda em até 10 linhas: arquivo, escolha
   principal, riscos, dúvidas. Indique `spec-tarefas` depois da aprovação, ou o
   `/fechar` para encerrar a sessão.

Não faz:
- Não escreve código.
- Não altera a spec: lacuna ou contradição volta para o humano.
