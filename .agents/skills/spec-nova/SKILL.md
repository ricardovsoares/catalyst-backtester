---
name: spec-nova
description: Redige a spec (O QUE e POR QUE) de uma cristalização ou regra nova, para
  aprovação humana. Use no Gate de Cristalização ou quando surgir regra de negócio nova.
argument-hint: "<tema ou V-xx: o que muda, por quê e decisões já tomadas>"
model: claude-opus-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Reúna a origem: V-xx aprovados em `specs/001-backtester/discovery.md`,
   `docs/c1-decisoes.md` e o pedido do humano. Leia só as seções necessárias.
3. Leia os artigos de `CONSTITUICAO.md` que o tema toca.
4. Redija a spec na pasta da funcionalidade em `specs/`: problema e porquê, escopo
   e fora de escopo, regras numeradas, critérios de aceite testáveis,
   dados usados, riscos e artigos aplicáveis.
5. Marque o que não souber como "[A DEFINIR]"; não invente regra.
6. Pare e peça aprovação. Responda em até 10 linhas: arquivo, regras
   principais, dúvidas em aberto. Indique `spec-plano` depois da aprovação, ou o
   `/fechar` para encerrar a sessão.

Não faz:
- Não escreve código nem decide o COMO (isso é de `spec-plano`).
- Não marca a própria spec como aprovada: só humanos aprovam.
