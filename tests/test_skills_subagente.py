"""Critérios de aceite de specs/ops/skills-subagente."""

import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
SUBAGENTES = {
    "aprovar": "claude-sonnet-5-6-medium",
    "implementar": "claude-sonnet-5-6-medium",
    "spec-leve": "claude-sonnet-5-6-medium",
    "spec-nova": "claude-opus-5-6-medium",
    "spec-plano": "claude-opus-5-6-medium",
    "spec-tarefas": "claude-sonnet-5-6-medium",
    # specs/ops/skills-ajustes (D4)
    "prototipo": "claude-sonnet-5-6-medium",
}
NA_CONVERSA = ("abrir", "ajuste", "fechar", "verificar-guardrails")
GRAVAM = (*SUBAGENTES, "abrir", "ajuste")
PROPOE_MENSAGEM = re.compile(r"prop(onha|õe|or|ondo) a mensagem", re.IGNORECASE)


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def partes(nome):
    _, cabecalho, corpo = ler(f".agents/skills/{nome}/SKILL.md").split("---\n", 2)
    return cabecalho.splitlines(), " ".join(corpo.split())


def faltando(texto, trechos):
    return [trecho for trecho in trechos if trecho not in texto]


@pytest.mark.parametrize(("nome", "modelo"), SUBAGENTES.items())
def test_ca1_n2_n3_rodam_em_subagente_com_o_mesmo_modelo(nome, modelo):
    cabecalho, _ = partes(nome)
    assert "subagent: true" in cabecalho
    assert f"model: {modelo}" in cabecalho


@pytest.mark.parametrize("nome", NA_CONVERSA)
def test_ca1_n1_rodam_na_conversa(nome):
    cabecalho, _ = partes(nome)
    assert not [li for li in cabecalho if li.startswith("subagent")]
    assert "model: swe-2-1-high" in cabecalho


@pytest.mark.parametrize("nome", SUBAGENTES)
def test_ca2_entrada_por_argumento_e_parada(nome):
    cabecalho, corpo = partes(nome)
    assert [li for li in cabecalho if li.startswith("argument-hint: ")]
    trechos = (
        "$ARGUMENTS",
        "Você não vê a conversa",
        "vazia ou faltar informação, pare e diga o que falta",
    )
    assert not faltando(corpo, trechos)


def test_ca3_spec_leve_so_redige():
    cabecalho, corpo = partes("spec-leve")
    texto = " ".join(cabecalho) + corpo
    for proibido in (
        "Executar",
        "executa.",
        "ruff",
        "tools/harness.py",
        "mensagem de commit",
        "Assistido-por",
    ):
        assert proibido not in texto, proibido
    trechos = ("Se mexe em regra", "pare e indique `spec-nova`", "peça aprovação")
    assert not faltando(corpo, trechos)


def test_ca3_implementar_confere_branch_e_aprovacao_e_registra():
    _, corpo = partes("implementar")
    passo_1 = re.search(r"\b1\. .*?(?= 2\. )", corpo)
    assert passo_1
    trechos = ("git branch --show-current", "`main`", "pare e avise")
    assert not faltando(passo_1[0], trechos)
    trechos = (
        "`Status: APROVADA` com nome e data",
        "preencha a seção 7",
        "CONCLUÍDA",
        "mantenha APROVADA se houver prova humana pendente",
    )
    assert not faltando(corpo, trechos)


def test_ca4_so_fechar_propoe_mensagem():
    propoem = [
        p.parent.name
        for p in (RAIZ / ".agents" / "skills").glob("*/SKILL.md")
        if PROPOE_MENSAGEM.search(" ".join(p.read_text(encoding="utf-8").split()))
    ]
    assert propoem == ["fechar"]


def test_ca4_formato_da_mensagem_no_fechar():
    _, corpo = partes("fechar")
    trechos = (
        "`<tipo>: <resumo>`",
        "1 linha",
        "até 3 linhas",
        "`Ref: <V-xx ou spec>`",
        "`Assistido-por: <agente>`",
        "comando pronto",
        "um `-m` por parte",
    )
    assert not faltando(corpo, trechos)
    posicoes = [corpo.index(trechos[i]) for i in (0, 2, 3, 4)]
    assert posicoes == sorted(posicoes)


@pytest.mark.parametrize("nome", GRAVAM)
def test_ca4_quem_grava_termina_no_fechar(nome):
    _, corpo = partes(nome)
    ultimo = re.split(r" \d+\. ", corpo.split("Não faz:")[0])[-1]
    assert "`/fechar`" in ultimo
    if nome == "implementar":
        assert ultimo.index("`verificar-guardrails`") < ultimo.index("`/fechar`")
    if nome == "ajuste":
        assert "fim da sessão" in ultimo


def test_ca5_linhas_no_agents():
    linhas = ler("AGENTS.md").splitlines()
    sessao = [li for li in linhas if "N1" in li]
    formato = [li for li in linhas if "Assistido-por" in li]
    assert len(sessao) == 1
    assert not faltando(sessao[0], ("subagent: true", *SUBAGENTES))
    assert len(formato) == 1
    trechos = ("`<tipo>: <resumo>`", "`Ref: <V-xx ou spec>`", "`/fechar`")
    assert not faltando(formato[0], trechos)
