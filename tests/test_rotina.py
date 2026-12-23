"""Critérios de aceite de specs/ops/rotina-ajuste."""

import importlib.util
import json
import subprocess
from pathlib import Path
from types import SimpleNamespace

RAIZ = Path(__file__).resolve().parent.parent
TMP = RAIZ / "tmp"


def ler(caminho):
    return (RAIZ / caminho).read_text(encoding="utf-8")


def modulo(caminho):
    spec = importlib.util.spec_from_file_location(
        Path(caminho).stem + "_rotina", RAIZ / caminho
    )
    carregado = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(carregado)
    return carregado


def test_ca1_tmp_fora_do_git():
    assert "tmp/" in ler(".gitignore").splitlines()
    comando = ["git", "ls-files", "tmp"]
    saida = subprocess.run(comando, cwd=RAIZ, check=True, capture_output=True).stdout
    assert not saida


def test_ca2_pytest_usa_tmp(request):
    assert Path(request.config.option.basetemp) == TMP / "pytest"
    assert (request.config.rootpath / request.config.getini("cache_dir")).parent == TMP


def test_ca2_cria_tmp_ausente(tmp_path):
    config = SimpleNamespace(option=SimpleNamespace(basetemp=None))
    modulo("conftest.py").preparar(config, tmp_path)
    assert (tmp_path / "tmp").is_dir()
    assert Path(config.option.basetemp) == tmp_path / "tmp" / "pytest"


def test_ca3_harness_redireciona_temporarios():
    harness = modulo("tools/harness.py")
    ambiente = harness.ambiente()
    for variavel in ("TEMP", "TMP", "TMPDIR", "PIP_CACHE_DIR"):
        assert Path(ambiente[variavel]).is_relative_to(TMP), variavel
    argumentos = dict(harness.passos())["vulnerabilidades"]
    caches = [a.partition("=")[2] for a in argumentos if a.startswith("--cache-dir=")]
    assert caches and Path(caches[0]).is_relative_to(TMP)


def test_ca4_skill_ajuste_tem_as_regras():
    texto = " ".join(ler(".agents/skills/ajuste/SKILL.md").split())
    regras = (
        "atual -> esperado",
        "um por linha",
        "sem as palavras Atual e Esperado",
        "único V-xx EM ANDAMENTO",
        "próxima rodada",
        "Log de rodadas",
        "pare e pergunte",
        "só o V-xx em andamento",
        "Dependência nova",
        "Art. V",
        "Teste existente alterado",
        "exigido pela constituição",
        "declare",
    )
    faltando = [regra for regra in regras if regra not in texto]
    assert not faltando, f"regras ausentes na skill: {faltando}"


def test_ca5_apagar_negado():
    negados = json.loads(ler(".devin/config.json"))["permissions"]["deny"]
    for comando in ("rm", "del", "erase", "rd", "rmdir", "Remove-Item"):
        assert f"Exec({comando})" in negados


def test_ca6_linha_no_agents():
    linhas = [linha for linha in ler("AGENTS.md").splitlines() if "tmp/" in linha]
    assert len(linhas) == 1
    assert "não apaga arquivos" in linhas[0]
