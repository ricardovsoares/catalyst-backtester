import ast
import datetime
import re
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SDKS_CORRETORA = ("alpaca", "ib_insync", "ibapi", "tradier", "robin_stocks")
PASTAS_IGNORADAS = {".git", ".venv", "__pycache__"}
VENCIMENTO_ACEITE_CVE_PILLOW = datetime.date(2027, 1, 22)


def caminhos_python():
    return [
        arquivo
        for arquivo in RAIZ.rglob("*.py")
        if arquivo != Path(__file__).resolve()
        and not PASTAS_IGNORADAS.intersection(arquivo.relative_to(RAIZ).parts)
    ]


def normaliza(nome):
    return re.sub(r"[-_.]+", "-", nome).lower()


def test_art_x_sem_sdk_de_corretora():
    arquivos = list(RAIZ.glob("requirements*.txt"))
    assert arquivos, "nenhum requirements*.txt encontrado"
    proibidos = tuple(normaliza(sdk) for sdk in SDKS_CORRETORA)
    achados = []
    for arquivo in arquivos:
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            nome = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)", linha)
            if not nome:
                continue
            pacote = normaliza(nome[1])
            # o prefixo cobre variantes como alpaca-py e alpaca-trade-api
            if any(pacote == p or pacote.startswith(f"{p}-") for p in proibidos):
                achados.append(f"{arquivo.name}: {linha.strip()}")
    assert not achados, f"SDK de corretora (Art. X): {achados}"


def modulos_importados(arquivo):
    for no in ast.walk(ast.parse(arquivo.read_bytes(), filename=str(arquivo))):
        if isinstance(no, ast.Import):
            yield from (alias.name for alias in no.names)
        elif isinstance(no, ast.ImportFrom) and not no.level:
            yield no.module


def test_art_x_sem_import_de_sdk_de_corretora():
    arquivos = [
        arquivo
        for arquivo in RAIZ.rglob("*.py")
        if arquivo != Path(__file__).resolve()
        and not PASTAS_IGNORADAS.intersection(arquivo.relative_to(RAIZ).parts)
    ]
    assert arquivos, "nenhum .py encontrado"
    achados = []
    for arquivo in arquivos:
        for modulo in modulos_importados(arquivo):
            pacote = modulo.split(".")[0].lower()
            # o prefixo cobre variantes como alpaca_trade_api
            if any(pacote == p or pacote.startswith(f"{p}_") for p in SDKS_CORRETORA):
                achados.append(f"{arquivo.relative_to(RAIZ)}: {modulo}")
    assert not achados, f"import de SDK de corretora (Art. X): {achados}"


def test_aceite_cve_pillow_sem_imagemath_nem_upload():
    """D4 e D5 de specs/ops/aceite-cve-pillow: fecha as portas do CVE-2026-137940."""
    achados = []
    for arquivo in caminhos_python():
        relativo = arquivo.relative_to(RAIZ)
        arvore = ast.parse(arquivo.read_bytes(), filename=str(arquivo))
        for no in ast.walk(arvore):
            if isinstance(no, ast.Attribute) and no.attr == "file_uploader":
                achados.append(f"{relativo}:{no.lineno} file_uploader (D5)")
            nomes = []
            if isinstance(no, ast.Import):
                nomes = [alias.name for alias in no.names]
            elif isinstance(no, ast.ImportFrom) and not no.level and no.module:
                nomes = [no.module] + [f"{no.module}.{a.name}" for a in no.names]
            for nome in nomes:
                if nome.lower().split(".")[:2] == ["pil", "imagemath"]:
                    achados.append(f"{relativo}:{no.lineno} {nome} (D4)")
    assert not achados, f"porta do CVE-2026-137940: {achados}"


def test_aceite_cve_pillow_nao_vencido():
    """CA6: aceite vence em 2027-01-22 (specs/ops/aceite-cve-pillow, D2)."""
    assert datetime.date.today() < VENCIMENTO_ACEITE_CVE_PILLOW, (
        f"aceite do CVE-2026-137940 venceu em {VENCIMENTO_ACEITE_CVE_PILLOW}: "
        "renovar por decisao registrada ou encerrar (specs/ops/aceite-cve-pillow)"
    )


def pacotes_fixados(texto):
    pacotes = {}
    for linha in texto.splitlines():
        linha = linha.strip()
        if not linha or linha.startswith("#") or "==" not in linha:
            continue
        nome, _, versao = linha.partition("==")
        pacotes[normaliza(nome)] = versao.split(";")[0].strip()
    return pacotes


def test_lock_bate_com_a_venv():
    lock = RAIZ / "requirements-lock.txt"
    assert lock.exists(), "requirements-lock.txt ausente (specs/ops/aceite-cve-pillow)"
    registrado = pacotes_fixados(lock.read_text(encoding="utf-8"))
    instalado = pacotes_fixados(
        subprocess.run(
            [sys.executable, "-m", "pip", "freeze"],
            check=True,
            capture_output=True,
            text=True,
        ).stdout
    )
    assert registrado == instalado, (
        f"lock diverge da .venv: so no lock={sorted(set(registrado) - set(instalado))}, "
        f"so na .venv={sorted(set(instalado) - set(registrado))}, "
        f"versoes diferentes={sorted(k for k in registrado if registrado.get(k) != instalado.get(k))}"
    )
    # D3: toda dependencia direta dos requirements esta no lock
    diretas = set()
    for arquivo in RAIZ.glob("requirements*.txt"):
        if arquivo.name == "requirements-lock.txt":
            continue
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            nome = re.match(r"\s*([A-Za-z0-9][A-Za-z0-9._-]*)==", linha)
            if nome:
                diretas.add(normaliza(nome[1]))
    faltando = sorted(diretas - set(registrado))
    assert not faltando, f"dependencia direta fora do lock: {faltando}"
