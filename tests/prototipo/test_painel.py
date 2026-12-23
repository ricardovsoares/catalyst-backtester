import json
import re
import tomllib
from pathlib import Path

import pyarrow as pa
import pytest
from streamlit.testing.v1 import AppTest

from prototipo import motor

RAIZ = Path(__file__).resolve().parents[2]


@pytest.fixture
def tela():
    app = AppTest.from_file(RAIZ / "prototipo" / "painel.py", default_timeout=30).run()
    assert not app.exception
    return app


def percentual_como_float(texto: str) -> float:
    if texto.startswith(":red["):
        texto = texto.removeprefix(":red[").removesuffix("]")
    return float(texto.rstrip("%").replace(",", "."))


def dados_do_grafico(grafico) -> pa.Table:
    (dataset,) = grafico.proto.datasets
    return pa.ipc.open_stream(dataset.data.data).read_all()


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


def test_grafico_fica_em_quadro_com_alto_relevo_sutil(tela):
    (quadro,) = [
        bloco for bloco in tela.get("flex_container") if bloco.key == "quadro-grafico"
    ]
    assert quadro.proto.flex_container.border is True
    assert [filho.type for filho in quadro.children.values()] == ["echarts_chart"]

    (estilo,) = tela.get("html")
    assert ".st-key-quadro-grafico" in estilo.proto.body
    assert "box-shadow" in estilo.proto.body


def test_cartoes_usam_o_mesmo_estilo_do_grafico(tela):
    for chave in ("quadro-retorno", "quadro-drawdown"):
        (quadro,) = [
            bloco for bloco in tela.get("flex_container") if bloco.key == chave
        ]
        assert [filho.type for filho in quadro.children.values()] == ["metric"]

    (estilo,) = tela.get("html")
    for chave in ("quadro-grafico", "quadro-retorno", "quadro-drawdown"):
        assert f".st-key-{chave}" in estilo.proto.body
    assert "background: #E8FFFF" in estilo.proto.body
    assert "box-shadow" in estilo.proto.body


def test_numeros_negativos_ficam_em_vermelho(tela):
    valores = {cartao.label: cartao.value for cartao in tela.metric}
    assert valores["Drawdown máximo"].startswith(":red[-")
    assert valores["Drawdown máximo"].endswith("]")
    assert not valores["Retorno total"].startswith(":red[")


def test_eixos_do_grafico_em_portugues(tela):
    (grafico,) = tela.get("echarts_chart")
    opcoes = json.loads(grafico.proto.spec)
    assert opcoes["xAxis"]["type"] == "category"
    assert opcoes["yAxis"]["axisLabel"]["formatter"] == "%'.,.0f"
    assert opcoes["series"][0]["encode"]["x"] == "eixo"

    rotulos = dados_do_grafico(grafico).column("eixo").to_pylist()
    meses = "Jan|Fev|Mar|Abr|Mai|Jun|Jul|Ago|Set|Out|Nov|Dez"
    assert all(
        re.fullmatch(rf"\d{{1,2}} (?:{meses})/\d{{2}}", rotulo) for rotulo in rotulos
    )
    assert any(" Abr/" in rotulo for rotulo in rotulos)
    assert not any("Apr" in rotulo for rotulo in rotulos)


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
        cartao.label: percentual_como_float(cartao.value) for cartao in tela.metric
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
