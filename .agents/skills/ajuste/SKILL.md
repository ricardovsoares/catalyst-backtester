---
name: ajuste
description: Aplica uma rodada de feedback de Discovery (itens "atual -> esperado")
  com teste de regressão e 1 linha de log por item. Use quando o usuário enviar
  uma rodada de ajustes.
model: swe-2-1-high
---
Entrada: itens no formato curto `atual -> esperado`, um por linha, sem as palavras
Atual e Esperado.

Antes de editar, leia `specs/001-backtester/discovery.md`:
- o V-xx da rodada é o único V-xx EM ANDAMENTO; se não houver exatamente um,
  pare e pergunte;
- o número da próxima rodada vem do Log de rodadas (R-01 se o log estiver vazio).

Regras fixas da rodada:
- Mude só o V-xx em andamento.
- Dependência nova: pare e pergunte (Art. V).
- Teste existente alterado: registre no Log de rodadas e avise na resposta.
- Acréscimo não pedido só se exigido pela constituição, e sempre declare.

1. Classifique cada item: cosmético, comportamento ou regra/dado.
   Regra/dado: pare esse item e sinalize "Engineering".
2. Localize por busca e leia só a faixa necessária.
3. Edite. Crie teste de regressão para cada item de comportamento,
   sempre com preços sintéticos.
4. Rode o teste específico: `python -m pytest tests/<arquivo>.py::<nome_do_teste>`.
5. Registre 1 linha por item no Log de rodadas de `specs/001-backtester/discovery.md`,
   apontando o V-xx.
6. Responda em até 10 linhas: item -> feito/pendente, arquivos, testes, dúvidas.
   Indique o `/fechar` no fim da sessão.

Não faz:
- Não atualiza contrato, spec nem manual.
- Não faz commit nem push (são do humano).
- Não toca produção nem lê dados reais (`data/snapshots`).
- Não apaga, pula nem afrouxa teste.
