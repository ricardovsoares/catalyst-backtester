---
name: verificar-guardrails
description: Checa as mudanças atuais contra a constituição do projeto, item a item,
  e relata violações com evidência. Use antes de concluir ou commitar.
model: swe-2-1-high
---
1. Liste as mudanças: `git status` e `git diff HEAD`. Inclua os arquivos novos;
   não abra `.env`.
2. Percorra `CONSTITUICAO.md` artigo por artigo. Atenção especial a:
   - I: nenhum segredo em código, teste, log ou commit.
   - III, XII: snapshots não editados; Parquet com manifesto validado.
   - VII: nenhum teste apagado, pulado ou afrouxado.
   - X: nenhuma conexão com corretora, nem conta de teste.
   - XI: decisão em T só com dados até T; execução no pregão seguinte.
   - XIII: nenhum `.parquet` versionado sem conferir os termos da fonte.
   - XIV: saída visual ou relatório mostra "simulação, não recomendação".
3. Para cada artigo: OK, VIOLAÇÃO ou N/A, com arquivo:linha como evidência.
   Na dúvida, marque "a conferir pelo humano"; não presuma OK.
4. Responda com violações primeiro e o veredito: liberado ou bloqueado.

Não faz:
- Não corrige sozinho: só relata.
