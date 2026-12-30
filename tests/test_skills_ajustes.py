"""Critérios de aceite de specs/ops/skills-ajustes."""

import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / ".agents" / "skills"


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def skill(nome):
    return " ".join(ler(SKILLS / nome / "SKILL.md").split())


def passo_1(nome):
    passo = re.search(
        r"^1\. .*?(?=^2\. )",
        ler(SKILLS / nome / "SKILL.md"),
        re.MULTILINE | re.DOTALL,
    )
    assert passo, nome
    return " ".join(passo[0].split())


def faltando(texto, trechos):
    return [trecho for trecho in trechos if trecho not in texto]


def test_ca1_verificar_excluida():
    assert not (SKILLS / "verificar").exists()


def test_ca1_implementar_absorve_a_verificacao():
    texto = skill("implementar")
    trechos = (
        "`.agents/skills/verificar-guardrails/SKILL.md`",
        "diff",
        "algo faltando",
        "fora do escopo",
        "regra sem teste",
        "teste apagado, pulado ou afrouxado",
        "no mesmo relatório",
        "violação mantém APROVADA",
    )
    assert not faltando(texto, trechos)
    assert "`verificar`" not in texto
    # a conferência vem antes de concluir a spec
    assert texto.index("verificar-guardrails/SKILL.md") < texto.index(
        "mude o Status para CONCLUÍDA"
    )
    ultimo = re.split(r" \d+\. ", texto.split("Não faz:")[0])[-1]
    assert ultimo.index("`verificar-guardrails`") < ultimo.index("`/fechar`")


@pytest.mark.parametrize("nome", ("spec-nova", "spec-plano", "spec-tarefas"))
def test_ca2_spec_confere_a_branch_no_passo_1(nome):
    trechos = ("git branch --show-current", "`main`", "pare e avise")
    assert not faltando(passo_1(nome), trechos)


def test_ca3_fechar_nao_lista_commit_pr_nem_merge():
    trechos = (
        "Descreva o estado depois da integração",
        "não liste o commit, o PR nem o merge da própria sessão como pendência",
    )
    assert not faltando(skill("fechar"), trechos)


def test_ca4_prototipo_cabecalho_e_entrada():
    cabecalho = ler(SKILLS / "prototipo" / "SKILL.md").split("---\n", 2)[1]
    linhas = (
        "name: prototipo",
        "triggers: [user]",
        "model: claude-sonnet-5-6-medium",
        "subagent: true",
        'argument-hint: "<V-xx> <decisões> | <V-xx> executar"',
    )
    assert not faltando(cabecalho.splitlines(), linhas)
    trechos = (
        "$ARGUMENTS",
        "Você não vê a conversa",
        "vazia ou faltar informação, pare e diga o que falta",
    )
    assert not faltando(skill("prototipo"), trechos)


def test_ca4_prototipo_modo_plano():
    texto = skill("prototipo")
    plano = texto[texto.index("Modo plano") : texto.index("Modo executar")]
    trechos = (
        "não está na `main`",
        "EM ANDAMENTO",
        "R-00",
        "`specs/001-backtester/planos/<V-xx>.md`",
        "decisões recebidas",
        "arquivos",
        "abordagem",
        "testes",
        "um caso calculado à mão",
        "escopo negativo",
        "os PROPOSTOS não entram nem ficam preparados",
        "lógica separada da tela",
        "nenhuma dependência nova",
        "pare sem escrever código",
    )
    assert not faltando(plano, trechos)


def test_ca4_prototipo_modo_executar():
    texto = skill("prototipo")
    executar = texto[texto.index("Modo executar") :]
    trechos = (
        "`Plano: APROVADO - <nome>, <data>`",
        "escrita pelo humano",
        "senão, pare",
        "testes antes da lógica",
        "`python tools/harness.py`",
        "1 linha R-00 no Log",
        "Não faça commit",
        "números do protótipo",
        "comando do painel",
        "`/ajuste`",
        "`/fechar`",
    )
    assert not faltando(executar, trechos)


def test_ca5_abrir_indica_o_prototipo():
    assert "`/prototipo <V-xx> <decisões>`" in skill("abrir")


@pytest.mark.parametrize("marca", ("Só o humano dispara", "subagent: true"))
def test_ca6_agents_cita_prototipo(marca):
    linhas = [li for li in ler("AGENTS.md").splitlines() if marca in li]
    assert len(linhas) == 1
    assert "prototipo" in linhas[0]
