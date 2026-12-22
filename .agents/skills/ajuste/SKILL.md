---
name: ajuste
description: Aplica uma rodada de feedback de Discovery (itens "Atual -> Esperado")
  com teste de regressão e 1 linha de log por item. Use quando o usuário enviar
  uma rodada de ajustes.
model: swe-2-1-high
---
1. Classifique cada item: cosmético, comportamento ou regra/dado.
   Regra/dado: pare esse item e sinalize "Engineering".
2. Localize por busca e leia só a faixa necessária.
3. Edite. Crie teste de regressão para cada item de comportamento,
   sempre com preços sintéticos.
4. Rode o teste específico: `python -m pytest tests/<arquivo>.py::<nome_do_teste>`.
5. Registre 1 linha por item no Log de rodadas de `specs/001-backtester/discovery.md`,
   apontando o V-xx.
6. Responda em até 10 linhas: item -> feito/pendente, arquivos, testes, dúvidas.

Não faz:
- Não atualiza contrato, spec nem manual.
- Não commita (o commit acontece em `aprovar` ou `fechar`).
- Não toca produção nem lê dados reais (`data/snapshots`).
- Não apaga, pula nem afrouxa teste.
