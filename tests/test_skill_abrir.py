"""Critérios de aceite de specs/ops/skill-abrir."""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def skill(nome):
    return " ".join(ler(f".agents/skills/{nome}/SKILL.md").split())


def faltando(texto, trechos):
    return [trecho for trecho in trechos if trecho not in texto]


def test_ca1_cabecalho_e_branch_no_passo_1():
    texto = ler(".agents/skills/abrir/SKILL.md")
    for trecho in (
        "name: abrir",
        'argument-hint: "<V-xx>"',
        "model: swe-2-1-high",
        "triggers: [user]",
    ):
        assert trecho in texto

    passo = re.search(r"^1\. .*?(?=^2\. )", texto, re.MULTILINE | re.DOTALL)
    assert passo
    passo = " ".join(passo[0].split())
    for trecho in ("git branch --show-current", "`main`", "pare e avise"):
        assert trecho in passo


def test_ca2_paradas_antes_da_edicao_e_contagem_do_timebox():
    texto = skill("abrir")
    paradas = (
        "for a principal (`main`)",
        "o V-xx não existe ou não está PROPOSTO",
        "outro está EM ANDAMENTO",
        "abrir passaria do Timebox",
    )
    edicao = texto.index("Só depois dessas paradas, edite")
    for parada in paradas:
        assert parada in texto
        assert texto.index(parada) < edicao

    assert (
        "Contam no Timebox os APROVADOS e os DESCARTADOS com linha no Log, "
        "mais o que se quer abrir." in texto
    )


def test_ca3_campos_da_abertura_manutencao_e_proibicoes():
    texto = skill("abrir")
    trechos = (
        "marque o V-xx como EM ANDAMENTO",
        "Última sessão",
        "`<data> - <V-xx> aberto`",
        "Em andamento",
        "`<V-xx>, escopo aceito pelo humano em <data>`",
        "Pendências",
        "primeiro protótipo, R-00",
        "Próximo passo",
        "plano do R-00",
        "Mantenha Timebox e Feito",
        "tire só pendências comprovadamente resolvidas",
        "na dúvida, mantenha e avise",
        "Não crie protótipo",
        "não escreva código",
        "não faça commit",
        "mostre o diff do `discovery.md`",
        "e pare",
    )
    assert not faltando(texto, trechos)


def test_ca4_agents_discovery_e_aprovar_refletem_os_donos():
    linhas = [li for li in ler("AGENTS.md").splitlines() if "Só o humano dispara" in li]
    assert len(linhas) == 1
    disparadas = linhas[0].split("Só o humano dispara:", 1)[1]
    assert "abrir" in disparadas

    titulo = (
        "## Estado atual (<= 15 linhas; `abrir` na abertura, `fechar` no fim da sessão)"
    )
    assert titulo in ler("specs/001-backtester/discovery.md")

    aprovar = ler(".agents/skills/aprovar/SKILL.md")
    assert "é do `fechar`" not in aprovar
    assert "`abrir` na abertura, `fechar` no fim da sessão" in aprovar
