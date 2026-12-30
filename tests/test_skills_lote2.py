"""Critérios de aceite de specs/ops/skills-lote2."""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SPEC = "specs/ops/skills-lote2/spec.md"


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def skill(nome):
    return " ".join(ler(f".agents/skills/{nome}/SKILL.md").split())


def faltando(texto, trechos):
    return [trecho for trecho in trechos if trecho not in texto]


def test_ca1_aprovar_consolida_com_e_sem_spec():
    trechos = (
        "Com spec existente: changelog, spec, contrato e manual",
        "Sem spec: só o `discovery.md`",
        "marque o V-xx APROVADO",
        "preencha a coluna Testes",
        "Não cria documento novo",
    )
    assert not faltando(skill("aprovar"), trechos)


def test_ca2_aprovar_nao_propoe_commit_e_pede_fechar():
    texto = skill("aprovar")
    assert not re.search(r"prop(onha|õe|or) a mensagem", texto, re.IGNORECASE)
    assert "Não faça commit" in texto
    passos = texto.split("Não faz:")[0]
    ultimo = re.split(r" \d+\. ", passos)[-1]
    assert "`/fechar`" in ultimo


def test_ca3_fechar_descreve_o_estado_depois_do_commit():
    trechos = (
        # specs/ops/skills-ajustes (D3)
        "Descreva o estado depois da integração",
        "não liste o commit, o PR nem o merge da própria sessão como pendência",
    )
    assert not faltando(skill("fechar"), trechos)


def test_ca4_versao_do_metodo_registrada_em_spec():
    linhas = [li for li in ler("AGENTS.md").splitlines() if "Versão do método" in li]
    assert len(linhas) == 1
    commit = re.search(r"commit ([0-9a-f]{7,40}) do catalyst-method", linhas[0])
    assert commit, linhas[0]
    specs = (RAIZ / "specs" / "ops").glob("*/spec.md")
    assert any(commit[1] in p.read_text(encoding="utf-8") for p in specs)


def test_ca4_registro_da_copia_manual():
    registro = ler(SPEC).split("## 7. Registro")[1]
    trechos = (
        "à mão pelo humano",
        "`CATALYST.md`",
        "`docs/catalyst/adaptador-devin.md`",
        "`docs/catalyst/letramento.md`",
        "`AGENTS.md`",
    )
    assert not faltando(registro, trechos)
