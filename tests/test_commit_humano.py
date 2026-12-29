"""Critérios de aceite de specs/ops/commit-humano."""

import json
import re
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
SKILLS = RAIZ / ".agents" / "skills"
# D2 inclui a spec-leve, além das duas citadas em CA2 a CA4
GRAVAVAM = ("aprovar", "fechar", "spec-leve")
# specs/ops/skills-lote2 (D2): aprovar deixou de propor a mensagem de commit
# specs/ops/skills-subagente (D3, D4): spec-leve só redige; só fechar propõe
PROPOEM = ("fechar",)


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def skill(nome):
    return " ".join(ler(SKILLS / nome / "SKILL.md").split())


def test_ca1_linha_no_agents():
    linhas = [
        li
        for li in ler("AGENTS.md").splitlines()
        if "commit e push são do humano" in li
    ]
    assert len(linhas) == 1


def test_ca2_nenhuma_skill_manda_commitar():
    ordem = re.compile(r"(?<!ão )\bcommite\b", re.IGNORECASE)
    mandam = [
        p.parent.name
        for p in SKILLS.glob("*/SKILL.md")
        if ordem.search(skill(p.parent))
    ]
    assert not mandam, f"skills que mandam commitar: {mandam}"


@pytest.mark.parametrize("nome", PROPOEM)
def test_ca2_ca3_prepara_propoe_e_para(nome):
    texto = skill(nome)
    regras = (
        "Não faça commit",
        "resumo do `git status`",
        "proponha a mensagem de commit",
        "`Ref:",
        "`Assistido-por: <agente>`",
        "e pare",
    )
    faltando = [regra for regra in regras if regra not in texto]
    assert not faltando, f"{nome}: {faltando}"


@pytest.mark.parametrize("nome", GRAVAVAM)
def test_ca4_passo_1_confere_a_branch(nome):
    texto = ler(SKILLS / nome / "SKILL.md")
    passo = re.search(r"^1\. .*?(?=^2\. )", texto, re.MULTILINE | re.DOTALL)
    assert passo, nome
    for trecho in ("git branch --show-current", "`main`", "pare e avise"):
        assert trecho in " ".join(passo[0].split()), f"{nome}: {trecho}"


def test_ca6_commit_e_push_negados():
    permissoes = json.loads(ler(".devin/config.json"))["permissions"]
    for comando in ("Exec(git commit)", "Exec(git push)"):
        assert comando in permissoes["deny"]
        assert comando not in permissoes["ask"]
