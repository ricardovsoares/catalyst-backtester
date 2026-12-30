# Discovery - Painel do backtester

## Estado atual (<= 15 linhas; `abrir` na abertura, `fechar` no fim da sessão)
- Última sessão: 2026-12-30 - spec leve `specs/ops/skills-ajustes` CONCLUÍDA: `verificar` excluída e absorvida pelo `implementar`; nova skill `prototipo`; `spec-nova`, `spec-plano` e `spec-tarefas` param na `main`.
- Timebox: até 3 V-xx.
- Feito: V-01 aprovado e integrado (PR #7): protótipo do painel com preços sintéticos, seed fixa, cruzamento de médias, cartões e gráfico estilizado em português.
- Em andamento: nenhum V-xx.
- Pendências (humano): na spec `skills-subagente`, acertar o registro de D6 na seção 7 e confirmar D8 e D9; conferir o `/session-stats` no primeiro uso de cada skill N2/N3, incluindo `prototipo`; levar ao método o que a seção 7 de `skills-subagente` e de `skills-ajustes` lista e o ajuste sobre os escritores do Estado atual.
- Próximo passo: decidir se V-02 entra em Discovery; se sim, numa branch nova, `/abrir` e depois `/prototipo V-02 <decisões>`.

## Decisões V-xx
| V-xx | Tema | Status | Testes |
|---|---|---|---|
| V-01 | Protótipo do painel em `prototipo/`: preços sintéticos de 1 ação fictícia gerados com seed fixa; estratégia de cruzamento de médias móveis; cartões de retorno total e drawdown máximo; gráfico da carteira | APROVADO | `tests/prototipo/test_motor.py`, `tests/prototipo/test_painel.py` |
| V-02 | Comparação com comprar e manter: segunda curva no gráfico e a diferença de retorno e drawdown | PROPOSTO | Nenhum ainda |
| V-03 | Parâmetros e operações: escolher as janelas das médias no painel e ver a tabela de compras e vendas | PROPOSTO | Nenhum ainda |

## Log de rodadas (append-only)
| Data | Rodada | V-xx | Mudança (1 linha) | Arquivos |
|---|---|---|---|---|
| 2026-12-23 | R-00 | V-01 | protótipo inicial | `prototipo/__init__.py`, `prototipo/motor.py`, `prototipo/painel.py`, `.streamlit/config.toml`, `tests/prototipo/test_motor.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-01 | V-01 | fundo #E8FFFF em tema claro | `.streamlit/config.toml`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-01 | V-01 | barra de título em cor harmonizada (#0F5E66) | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-01 | V-01 | retorno total e drawdown máximo em quadros com texto centralizado | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-01 | V-01 | linha vertical no gráfico com data e valor da carteira; `st.line_chart` trocado por `st.echarts_chart` (do próprio streamlit); teste existente alterado: inventário da tela (tipo do gráfico) | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-01 | V-01 | aviso "Simulação, não recomendação" com ícone na barra de título e também dentro do gráfico (Art. XIV: tela cheia e PNG baixado); testes existentes alterados: texto do aviso e inventário da tela (warning -> markdown) | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-02 | V-01 | gráfico dentro de retângulo com borda e sombra sutil de alto-relevo | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-03 | V-01 | fundo do quadro do gráfico na cor da página (#E8FFFF) | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-03 | V-01 | cartões de retorno e drawdown com o mesmo fundo, borda e sombra do quadro do gráfico | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-03 | V-01 | números negativos dos cartões em vermelho com markdown nativo; teste existente alterado: leitura do valor remove o invólucro `:red[...]` | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
| 2026-12-23 | R-03 | V-01 | eixos do gráfico em português: meses abreviados em pt-BR e milhar com ponto | `prototipo/painel.py`, `tests/prototipo/test_painel.py` |
