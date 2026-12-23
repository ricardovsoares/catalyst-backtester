"""Tela do protótipo: python -m streamlit run prototipo/painel.py"""

import pandas as pd
import streamlit as st

from prototipo import motor

AVISO = "Simulação, não recomendação"
MESES_ABREVIADOS = (
    "Jan",
    "Fev",
    "Mar",
    "Abr",
    "Mai",
    "Jun",
    "Jul",
    "Ago",
    "Set",
    "Out",
    "Nov",
    "Dez",
)
FORMATO_MILHAR_PT_BR = "%'.,.0f"
ESTILO = """
<style>
.st-key-barra-titulo {
    background: #0F5E66; border-radius: 0.5rem; padding: 0.75rem 0.75rem 0.75rem 1.25rem;
}
.st-key-barra-titulo h1 { color: #FFFFFF; }
.st-key-aviso {
    background: #E8FFFF; color: #12343B; border-radius: 0.375rem;
    padding: 0.25rem 0.625rem;
}
.st-key-metricas { text-align: center; }
.st-key-metricas label { display: block; width: 100%; text-align: center; }
.st-key-metricas label > div { justify-content: center; }
.st-key-quadro-grafico,
.st-key-quadro-retorno,
.st-key-quadro-drawdown {
    background: #E8FFFF;
    border-radius: 0.5rem;
    box-shadow: 0 0.25rem 0.75rem rgb(18 52 59 / 12%), 0 0.0625rem 0.125rem rgb(18 52 59 / 8%);
}
</style>
"""


def percentual(valor: float) -> str:
    return f"{valor:.1%}".replace(".", ",")


def percentual_com_alerta(valor: float) -> str:
    texto = percentual(valor)
    return f":red[{texto}]" if valor < 0 else texto


def moeda(valor: float) -> str:
    return f"{valor:,.2f}".translate(str.maketrans(",.", ".,"))


def rotulo_do_eixo(data: pd.Timestamp) -> str:
    mes = MESES_ABREVIADOS[data.month - 1]
    return f"{data.day} {mes}/{data.year % 100:02d}"


def grafico_da_carteira(carteira: pd.Series) -> dict:
    dados = pd.DataFrame(
        {
            "dia": carteira.index,
            "eixo": carteira.index.map(rotulo_do_eixo),
            "carteira": carteira.to_numpy(),
            "Data": carteira.index.strftime("%d/%m/%Y"),
            "Valor": carteira.map(moeda).to_numpy(),
        }
    )
    return {
        # Dentro do gráfico, o aviso também sai na tela cheia e no PNG baixado.
        "title": {
            "text": AVISO,
            "right": 0,
            "top": 0,
            "textStyle": {"fontSize": 12, "fontWeight": "normal"},
        },
        "dataset": {"source": dados},
        "tooltip": {
            "trigger": "axis",
            "axisPointer": {
                "type": "line",
                "lineStyle": {"type": "solid", "width": 1.5, "color": "#12343B"},
            },
            "formatter": "{@Data}<br/>Carteira: <b>{@Valor}</b>",
        },
        "xAxis": {"type": "category"},
        "yAxis": {
            "type": "value",
            "scale": True,
            "axisLabel": {"formatter": FORMATO_MILHAR_PT_BR},
        },
        "series": [
            {
                "type": "line",
                "showSymbol": False,
                "encode": {"x": "eixo", "y": "carteira"},
            }
        ],
    }


resultado = motor.simular()
capital = f"{motor.CAPITAL_INICIAL:,.0f}".replace(",", ".")

st.html(ESTILO)
with st.container(
    key="barra-titulo",
    horizontal=True,
    horizontal_alignment="distribute",
    vertical_alignment="top",
):
    st.title("Backtester", anchor=False, width="content")
    with st.container(key="aviso", width="content"):
        st.markdown(f":material/info: {AVISO}", width="content")

with st.container(key="metricas"):
    coluna_retorno, coluna_drawdown = st.columns(2)
    with coluna_retorno.container(key="quadro-retorno"):
        st.metric(
            "Retorno total", percentual_com_alerta(resultado.retorno), border=True
        )
    with coluna_drawdown.container(key="quadro-drawdown"):
        st.metric(
            "Drawdown máximo", percentual_com_alerta(resultado.drawdown), border=True
        )

st.subheader("Valor da carteira")
with st.container(key="quadro-grafico", border=True):
    st.echarts_chart(
        grafico_da_carteira(resultado.carteira),
        alt=f"Valor diário da carteira: retorno total de {percentual(resultado.retorno)} "
        f"e drawdown máximo de {percentual(resultado.drawdown)}. "
        f"{AVISO}.",
    )
st.caption(
    f"Preços sintéticos de uma ação fictícia, seed {motor.SEED}, "
    f"{motor.PREGOES} pregões. Médias móveis de {motor.JANELA_CURTA} e "
    f"{motor.JANELA_LONGA} pregões; execução no fechamento do pregão seguinte ao "
    f"sinal. Capital inicial {capital}, sem custos."
)
