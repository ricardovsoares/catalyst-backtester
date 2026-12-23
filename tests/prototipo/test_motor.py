import pandas as pd
import pytest

from prototipo import motor


def test_mesma_seed_gera_os_mesmos_precos_e_resultados():
    a, b = motor.simular(), motor.simular()
    pd.testing.assert_series_equal(a.precos, b.precos, check_exact=True)
    pd.testing.assert_series_equal(a.carteira, b.carteira, check_exact=True)
    assert (a.retorno, a.drawdown) == (b.retorno, b.drawdown)


def test_seed_diferente_gera_precos_diferentes():
    assert not motor.gerar_precos(1).equals(motor.gerar_precos(2))


def test_precos_tem_dois_anos_de_pregoes_e_comecam_em_100():
    precos = motor.gerar_precos()
    assert len(precos) == 504
    assert precos.iloc[0] == 100
    assert (precos > 0).all()
    assert precos.index.is_unique and precos.index.is_monotonic_increasing
    assert (precos.index.day_of_week < 5).all()


@pytest.mark.parametrize("fator", [0.1, 10])
@pytest.mark.parametrize("t", [49, 50, 100, 250, 400, 502])
def test_mudar_precos_depois_de_t_nao_muda_decisoes_ate_t(t, fator):
    precos = motor.gerar_precos()
    alterados = precos.copy()
    alterados.iloc[t + 1 :] *= fator
    antes, depois = motor.calcular_sinais(precos), motor.calcular_sinais(alterados)
    pd.testing.assert_series_equal(antes.iloc[: t + 1], depois.iloc[: t + 1])
    pd.testing.assert_series_equal(
        motor.calcular_carteira(precos, antes).iloc[: t + 1],
        motor.calcular_carteira(alterados, depois).iloc[: t + 1],
        check_exact=True,
    )


def test_sinal_so_existe_com_50_fechamentos():
    sinais = motor.calcular_sinais(pd.Series(range(100, 160), dtype=float))
    assert not sinais.iloc[:49].any()
    assert sinais.iloc[49:].all()


def test_sem_compra_quando_a_media_curta_esta_abaixo_da_longa():
    assert not motor.calcular_sinais(pd.Series(range(160, 100, -1), dtype=float)).any()


def test_execucao_no_fechamento_do_pregao_seguinte():
    # Compra sinalizada no dia 0 e executada a 200 no dia 1: 50 ações.
    # Venda sinalizada no dia 2 e executada a 180 no dia 3: caixa de 9.000.
    precos = pd.Series([100.0, 200.0, 220.0, 180.0, 360.0])
    sinais = pd.Series([True, True, False, False, False])
    carteira = motor.calcular_carteira(precos, sinais)
    assert carteira.tolist() == pytest.approx([10_000, 10_000, 11_000, 9_000, 9_000])


def test_retorno_total_calculado_a_mao():
    carteira = pd.Series([10_000.0, 12_000.0, 9_000.0, 11_000.0])
    assert motor.retorno_total(carteira) == pytest.approx(0.10)


@pytest.mark.parametrize(
    ("valores", "esperado"),
    [
        ([10_000, 12_000, 9_000, 11_000], -0.25),
        # o menor valor (9.000) não é o fim da maior queda (20.000 -> 12.000)
        ([10_000, 12_000, 9_000, 20_000, 12_000], -0.40),
        ([10_000, 11_000, 12_000], 0),
    ],
)
def test_drawdown_maximo_calculado_a_mao(valores, esperado):
    carteira = pd.Series(valores, dtype=float)
    assert motor.drawdown_maximo(carteira) == pytest.approx(esperado)
