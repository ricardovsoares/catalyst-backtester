---
name: spec-leve
description: Redige spec, plano e tarefas num único arquivo para mudança pequena ou
  de operação e, depois da aprovação humana, executa. Use em Engineering quando a
  mudança couber nos limites da seção 3.5 do CATALYST.md.
argument-hint: "<mudança>"
model: claude-sonnet-5-6-medium
triggers: [user]
---
Redigir:
1. Leia a seção 3.5 do CATALYST.md e confira os limites. Se passar deles,
   pare e indique `spec-nova`.
2. Se mexe em regra, avise que a redação pede N3 e espere o humano trocar o modelo.
3. Redija spec, plano e tarefas num único arquivo, no local e formato da 3.5.
4. Pare e peça aprovação humana explícita.

Executar (só depois da aprovação):
5. Escreva o teste antes da regra e veja-o falhar; depois o código mínimo.
6. Rode `ruff check .` e `python tools/harness.py`. Vermelho: pare e relate.
7. Commite citando a spec leve, com a linha `Assistido-por: <agente>`.

Não faz:
- Não executa sem aprovação; não passa dos limites da 3.5.
- Não faz push, não instala pacote e não publica sem confirmação humana.
