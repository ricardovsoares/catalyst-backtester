---
name: prototipo
description: Planeja e, com o plano aprovado pelo humano, cria o primeiro protótipo
  (R-00) do V-xx em andamento. Use em Discovery depois de abrir o V-xx.
argument-hint: "<V-xx> <decisões> | <V-xx> executar"
model: claude-sonnet-5-6-medium
subagent: true
triggers: [user]
---
Entrada: `$ARGUMENTS`
Você não vê a conversa: use só essa entrada e os arquivos. Se ela estiver vazia ou
faltar informação, pare e diga o que falta.

Modo pela entrada: `<V-xx> <decisões>` é o plano; `<V-xx> executar` é a execução.

Modo plano:

1. Confira que você não está na `main` (`git branch --show-current`), que o V-xx está
   EM ANDAMENTO em `specs/001-backtester/discovery.md` e que não há R-00 dele no Log
   de rodadas. Se algo falhar, pare e avise.
2. Leia a linha do V-xx, o AGENTS.md e os artigos de `CONSTITUICAO.md` que tocam a
   tela e os dados.
3. Grave em `specs/001-backtester/planos/<V-xx>.md` as decisões recebidas e um plano
   curto: arquivos, abordagem, testes e um caso calculado à mão.
   - Inclua o escopo negativo: só o V-xx; os PROPOSTOS não entram nem ficam preparados.
   - Mantenha a lógica separada da tela e nenhuma dependência nova.
4. Responda em até 10 linhas e pare sem escrever código. Peça ao humano que revise o
   arquivo, escreva nele a linha de aprovação e rode `/prototipo <V-xx> executar`;
   indique o `/fechar` para encerrar a sessão.

Modo executar:

1. Confira de novo a branch, o V-xx EM ANDAMENTO e a falta de R-00, como no plano.
2. Exija no arquivo do plano a linha `Plano: APROVADO - <nome>, <data>`, escrita pelo
   humano; senão, pare. Nunca escreva essa linha.
3. Siga o plano: testes antes da lógica, com preços sintéticos; veja-os falhar; depois
   o código.
4. Rode `ruff check .`, `ruff format .` e `python tools/harness.py`. Vermelho: corrija
   o código, nunca o teste; se persistir, pare e relate.
5. Registre 1 linha R-00 no Log de rodadas (V-xx, "protótipo inicial", arquivos).
   Não faça commit nem push.
6. Responda em até 10 linhas: arquivos, harness, números do protótipo e o comando do
   painel. Indique `/ajuste` para as rodadas e, no fim, o `/fechar`.

Não faz:
- Não aprova o plano nem o V-xx: só humanos aprovam.
- Não cria nem prepara nada de V-xx PROPOSTO; não toca código de produção.
- Não lê dados reais (`data/snapshots`); não instala pacote.
- Não apaga, pula nem afrouxa teste.
