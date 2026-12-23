---
name: spec-leve
description: Redige spec, plano e tarefas num único arquivo para mudança pequena ou
  de operação e, depois da aprovação humana, executa. Use em Engineering quando a
  mudança couber nos limites da seção 3.5 do CATALYST.md.
argument-hint: "<mudança>"
model: claude-sonnet-5-6-medium
triggers: [user]
---
Antes de redigir ou executar:
1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.

Redigir:
2. Leia a seção 3.5 do CATALYST.md e confira os limites. Se passar deles,
   pare e indique `spec-nova`.
3. Se mexe em regra, avise que a redação pede N3 e espere o humano trocar o modelo.
4. Redija spec, plano e tarefas num único arquivo, no local e formato da 3.5.
5. Pare e peça aprovação humana explícita.

Executar (só depois da aprovação):
6. Escreva o teste antes da regra e veja-o falhar; depois o código mínimo.
7. Rode `ruff check .` e `python tools/harness.py`. Vermelho: pare e relate.
8. Não faça commit: mostre o resumo do `git status`, proponha a mensagem de commit
   com as linhas `Ref: <spec leve>` e `Assistido-por: <agente>`, e pare.

Não faz:
- Não executa sem aprovação; não passa dos limites da 3.5.
- Não faz commit nem push; não instala pacote e não publica sem confirmação humana.
