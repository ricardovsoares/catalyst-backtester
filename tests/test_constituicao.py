import ast
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SDKS_CORRETORA = ("alpaca", "ib_insync", "ibapi", "tradier", "robin_stocks")
PASTAS_IGNORADAS = {".git", ".venv", "__pycache__"}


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
