---
name: spec-leve
description: Redige spec, plano e tarefas num único arquivo para mudança pequena ou
  de operação e para, à espera da aprovação humana. Use em Engineering quando a
  mudança couber nos limites da seção 3.5 do CATALYST.md.
argument-hint: "<mudança: o que muda, por quê e decisões já tomadas>"
model: claude-sonnet-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Leia a seção 3.5 do CATALYST.md e confira os limites. Se passar deles,
   pare e indique `spec-nova`.
3. Se mexe em regra, a redação pede N3: pare e indique `spec-nova`.
4. Redija spec, plano e tarefas num único arquivo, no local e formato da 3.5.
5. Pare e peça aprovação humana explícita, registrada no Status do arquivo com nome e
   data. Responda em até 10 linhas: arquivo, decisões, dúvidas. Indique
   `implementar` depois da aprovação, ou o `/fechar` para encerrar a sessão.

Não faz:
- Não escreve código nem teste; não passa dos limites da 3.5.
- Não marca a própria spec como aprovada: só humanos aprovam.
- Não faz commit nem push; não instala pacote e não publica sem confirmação humana.
