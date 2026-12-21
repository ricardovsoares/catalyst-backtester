# Decisões iniciais (C1) - catalyst-backtester
> Aprovado por Ricardo em 2026-12-21. Fonte para a constituição, o AGENTS.md e a primeira spec.

## Problema
Testar estratégias de investimento em ações dos EUA usando dados históricos, antes de
arriscar dinheiro. Hoje isso é feito de forma manual e sem registro. O backtester mostra,
de forma reproduzível, quanto uma estratégia teria rendido e qual foi o risco no caminho.

## Dados
| Dado | Sensível? | Regra |
|---|---|---|
| Preços diários históricos (abertura, máxima, mínima, fechamento, volume) | Não | Snapshot em Parquet com manifesto JSON (fonte, data da coleta, período, colunas, nº de linhas, hash) |
| Parâmetros das estratégias | Não | Versionados no repositório |
| Credenciais de corretora | Sim | Não existem no projeto; nenhuma conexão com corretora |
| Carteira real do autor | Sim | Fora do projeto |

## Pronto da primeira entrega
Estratégia de cruzamento de médias móveis em 1 ação (ex.: AAPL), sobre um snapshot fixo,
mostrando retorno total, drawdown máximo e gráfico da carteira. Mesma entrada, mesmo resultado.

## Riscos
| Risco | Antídoto |
|---|---|
| Viés de antecipação (look-ahead) | Teste que falha se a estratégia usar dado do futuro |
| Dados ruins (dia faltando, desdobramento não ajustado) | Contrato de dados com validação |
| Termos de uso da fonte | Conferir termos; .parquet fora do Git até lá |
| Falsa confiança | Aviso permanente "simulação, não recomendação" |

## Ferramenta e níveis
Devin CLI no Windows. N1 swe-2-1-high, N2 claude-sonnet-5-6-medium, N3 claude-opus-5-6-medium
(docs/catalyst/adaptador-devin.md).

## Perfil de domínio (CATALYST.md 3.6)
Dados e ML (motor e métricas) + Front-end (painel). Python.
