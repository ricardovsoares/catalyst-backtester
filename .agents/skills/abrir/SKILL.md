---
name: abrir
description: Registra a abertura de um V-xx cujo escopo o humano aceitou, deixando
  a tabela Decisões V-xx e o Estado atual coerentes. Disparada só pelo humano.
argument-hint: "<V-xx>"
model: swe-2-1-high
triggers: [user]
---
1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Confirme o `<V-xx>` recebido. Antes de editar, leia
   `specs/001-backtester/discovery.md` e pare e avise se:
   - o V-xx não existe ou não está PROPOSTO;
   - outro está EM ANDAMENTO;
   - abrir passaria do Timebox (hora de cristalizar).
   Contam no Timebox os APROVADOS e os DESCARTADOS com linha no Log, mais o que
   se quer abrir.
3. Só depois dessas paradas, edite o `discovery.md`: na tabela Decisões V-xx,
   marque o V-xx como EM ANDAMENTO e reescreva o Estado atual assim:
   - Última sessão: `<data> - <V-xx> aberto`.
   - Em andamento: `<V-xx>, escopo aceito pelo humano em <data>`.
   - Pendências: inclui primeiro protótipo, R-00.
   - Próximo passo: plano do R-00, com `/prototipo <V-xx> <decisões>`.
   Use a data de hoje em AAAA-MM-DD no lugar de `<data>`. Mantenha Timebox e
   Feito; tire só pendências comprovadamente resolvidas; na dúvida, mantenha e
   avise.
4. Não crie protótipo, não escreva código, não faça commit: mostre o diff do
   `discovery.md` e pare.
5. Responda em até 10 linhas: V-xx aberto, paradas conferidas, pendências
   mantidas ou retiradas. Indique `/prototipo <V-xx> <decisões>` como próximo passo
   e o `/fechar` para encerrar a sessão.

Não faz:
- Não aprova o V-xx; só registra o escopo aceito.
- Não altera o Log de rodadas.
- Não faz commit nem push; não publica sem confirmação humana.
