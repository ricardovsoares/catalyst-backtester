"""Preços sintéticos, sinais, carteira e métricas do protótipo (sem tela)."""

import math
import random
from dataclasses import dataclass

import pandas as pd

SEED = 42
PREGOES = 504
INICIO = "2023-01-02"
PRECO_INICIAL = 100.0
MEDIA_DIARIA = 0.0003
VOLATILIDADE_DIARIA = 0.015
JANELA_CURTA = 20
JANELA_LONGA = 50
CAPITAL_INICIAL = 10_000.0


@dataclass(frozen=True)
class Resultado:
    precos: pd.Series
    carteira: pd.Series
    retorno: float
    drawdown: float


def gerar_precos(seed: int = SEED) -> pd.Series:
    """Fechamentos por passeio aleatório geométrico, em dias úteis sem feriados."""
    sorteio = random.Random(seed)
    precos = [PRECO_INICIAL]
    for _ in range(PREGOES - 1):
        variacao = sorteio.gauss(MEDIA_DIARIA, VOLATILIDADE_DIARIA)
        precos.append(precos[-1] * math.exp(variacao))
    return pd.Series(precos, index=pd.bdate_range(INICIO, periods=PREGOES))


def calcular_sinais(precos: pd.Series) -> pd.Series:
    """True = ficar comprado; decidido no fechamento de T só com preços até T."""
    curta = precos.rolling(JANELA_CURTA).mean()
    longa = precos.rolling(JANELA_LONGA).mean()
    return curta > longa


def calcular_carteira(precos: pd.Series, sinais: pd.Series) -> pd.Series:
    """Valor diário; o sinal de T é executado no fechamento do pregão seguinte."""
    # Executado no fechamento de T+1, o sinal de T só rende a partir de T+2.
    comprado = sinais.shift(2, fill_value=False)
    fatores = (precos / precos.shift(1)).where(comprado, 1.0)
    return CAPITAL_INICIAL * fatores.cumprod()


def retorno_total(carteira: pd.Series) -> float:
    return float(carteira.iloc[-1] / carteira.iloc[0] - 1)


def drawdown_maximo(carteira: pd.Series) -> float:
    """Pior queda diária em relação ao maior valor da carteira até aquele dia."""
    return float((carteira / carteira.cummax() - 1).min())


def simular(seed: int = SEED) -> Resultado:
    precos = gerar_precos(seed)
    carteira = calcular_carteira(precos, calcular_sinais(precos))
    return Resultado(
        precos, carteira, retorno_total(carteira), drawdown_maximo(carteira)
    )
