# Discovery - Painel do backtester

## Estado atual (<= 15 linhas; atualizado pela skill fechar)
- Última sessão: 2026-12-22 - Discovery iniciado; nenhuma rodada realizada.
- Timebox: até 3 V-xx.
- Em andamento: V-01 (escopo aceito por Ricardo em 2026-12-22)
- Pendências: primeira rodada do V-01 (R-01).

## Decisões V-xx
| V-xx | Tema | Status | Testes |
|---|---|---|---|
| V-01 | Protótipo do painel em `prototipo/`: preços sintéticos de 1 ação fictícia gerados com seed fixa; estratégia de cruzamento de médias móveis; cartões de retorno total e drawdown máximo; gráfico da carteira | EM ANDAMENTO | Nenhum ainda |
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
