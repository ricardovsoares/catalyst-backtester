import json
import tomllib
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

from prototipo import motor

RAIZ = Path(__file__).resolve().parents[2]


@pytest.fixture
def tela():
    app = AppTest.from_file(RAIZ / "prototipo" / "painel.py", default_timeout=30).run()
    assert not app.exception
    return app


def test_aviso_de_simulacao_na_tela(tela):
    assert [aviso.value for aviso in tela.markdown] == [
        ":material/info: Simulação, não recomendação"
    ]


def test_grafico_tem_aviso_e_linha_vertical_com_data_e_valor(tela):
    (grafico,) = tela.get("echarts_chart")
    opcoes = json.loads(grafico.proto.spec)
    assert opcoes["title"]["text"] == "Simulação, não recomendação"
    assert opcoes["tooltip"]["trigger"] == "axis"
    assert opcoes["tooltip"]["axisPointer"]["type"] == "line"
    assert "{@Data}" in opcoes["tooltip"]["formatter"]
    assert "{@Valor}" in opcoes["tooltip"]["formatter"]


def test_barra_de_titulo_e_quadros_estilizados(tela):
    (estilo,) = tela.get("html")
    for chave in ("barra-titulo", "aviso", "metricas"):
        assert f".st-key-{chave}" in estilo.proto.body
    assert all(cartao.proto.show_border for cartao in tela.metric)


def test_fundo_da_tela():
    config = tomllib.loads((RAIZ / ".streamlit" / "config.toml").read_text("utf-8"))
    assert config["theme"]["base"] == "light"
    assert config["theme"]["backgroundColor"] == "#E8FFFF"


def test_cartoes_mostram_as_metricas_do_motor(tela):
    resultado = motor.simular()
    cartoes = {
        cartao.label: float(cartao.value.rstrip("%").replace(",", "."))
        for cartao in tela.metric
    }
    assert cartoes == {
        "Retorno total": pytest.approx(resultado.retorno * 100, abs=0.05),
        "Drawdown máximo": pytest.approx(resultado.drawdown * 100, abs=0.05),
    }


def test_tela_cita_seed_parametros_e_dados_sinteticos(tela):
    legenda = " ".join(item.value for item in tela.caption)
    for trecho in ("sintéticos", "seed 42", "20 e 50", "10.000"):
        assert trecho in legenda


def test_tela_tem_so_os_elementos_do_v01(tela):
    layout = {"main", "sidebar", "flex_container", "column"}
    elementos = [*tela.main, *tela.sidebar]
    assert [item.type for item in elementos if item.type not in layout] == [
        "title",
        "markdown",
        "metric",
        "metric",
        "subheader",
        "echarts_chart",
        "caption",
    ]


def test_telemetria_do_streamlit_desligada():
    config = tomllib.loads((RAIZ / ".streamlit" / "config.toml").read_text("utf-8"))
    assert config["browser"]["gatherUsageStats"] is False
