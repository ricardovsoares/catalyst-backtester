---
name: spec-plano
description: Redige o plan técnico de uma spec aprovada, com alternativas e riscos.
  Use em Engineering depois que o humano aprovar a spec.
argument-hint: "<pasta da spec>"
model: claude-opus-5-6-medium
triggers: [user]
---
1. Confirme que a spec está aprovada por um humano; se não, pare.
2. Leia a spec e os artigos de `CONSTITUICAO.md` que ela cita.
3. Localize por busca o código afetado e leia só as faixas necessárias.
4. Redija o plan na pasta da spec: abordagem, alternativas consideradas e
   motivo da escolha, arquivos afetados, dados e contratos, estratégia de
   testes, riscos com mitigação e como desfazer.
5. Mostre como o plan respeita os artigos aplicáveis (ex.: look-ahead, XI).
6. Pacote novo: liste como decisão do humano; não instale.
7. Pare e peça aprovação. Responda em até 10 linhas: arquivo, escolha
   principal, riscos, dúvidas.

Não faz:
- Não escreve código.
- Não altera a spec: lacuna ou contradição volta para o humano.
