---
name: fechar
description: Encerra a sessão de trabalho atualizando o Estado atual e as tasks,
  commitando a sessão e listando pendências. Disparada só pelo humano.
model: swe-2-1-high
triggers: [user]
---
1. Veja o que mudou na sessão: `git status` e `git diff --stat`.
2. Atualize a seção Estado atual de `specs/001-backtester/discovery.md`
   (até 15 linhas): feito, em andamento, próximo passo.
3. Se houver tasks da spec em curso, marque só as realmente concluídas.
4. Rode `python tools/harness.py`. Vermelho: não commite; relate a falha
   e registre-a como pendência.
5. Confira que não há segredo, `.env` nem `.parquet` no diff.
6. Commite os arquivos da sessão, citando o V-xx ou a spec e com a linha
   `Assistido-por: <agente>`.
7. Responda em até 10 linhas: commit, harness, pendências, próximo passo.

Não faz:
- Não reescreve outros documentos.
- Não faz push nem publica sem confirmação humana.
