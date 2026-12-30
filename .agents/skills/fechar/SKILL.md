---
name: fechar
description: Encerra a sessão de trabalho atualizando o Estado atual e as tasks,
  propondo a mensagem de commit e listando pendências. Disparada só pelo humano.
model: swe-2-1-high
triggers: [user]
---
1. Antes de qualquer coisa, confira a branch: `git branch --show-current`. Se for a
   principal (`main`), pare e avise.
2. Veja o que mudou na sessão: `git status` e `git diff --stat`.
3. Atualize a seção Estado atual de `specs/001-backtester/discovery.md`
   (até 15 linhas): feito, em andamento, próximo passo. Descreva o estado depois da
   integração: não liste o commit, o PR nem o merge da própria sessão como pendência.
4. Se houver tasks da spec em curso, marque só as realmente concluídas.
5. Rode `python tools/harness.py`. Vermelho: relate a falha e registre-a como
   pendência.
6. Confira que não há segredo, `.env` nem `.parquet` no diff.
7. Não faça commit: mostre o resumo do `git status`, proponha a mensagem de commit
   dos arquivos da sessão e pare. Com harness vermelho, não proponha mensagem.
   Formato, nesta ordem:
   - título `<tipo>: <resumo>` em 1 linha;
   - corpo opcional, de até 3 linhas;
   - `Ref: <V-xx ou spec>`;
   - `Assistido-por: <agente>`.
   Entregue também o comando pronto para o humano rodar, com um `-m` por parte.
8. Responda em até 10 linhas, além do resumo e da mensagem: harness, pendências,
   próximo passo.

Não faz:
- Não reescreve outros documentos.
- Não faz commit nem push; não publica sem confirmação humana.
