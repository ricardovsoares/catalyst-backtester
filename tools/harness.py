"""Harness: lint, formatação, segredos, vulnerabilidades e testes; para no primeiro erro."""

import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LINHA_DE_BASE = ".secrets.baseline"
TMP = RAIZ / "tmp"


def ambiente():
    """Ambiente dos subprocessos: temporários só em tmp/ (specs/ops/rotina-ajuste, D4)."""
    # a pasta precisa existir, senão o tempfile volta em silêncio para a do sistema
    TMP.mkdir(exist_ok=True)
    # sem UTF-8, o detect-secrets no Windows pula em silêncio arquivos acentuados
    return {
        **os.environ,
        "PYTHONUTF8": "1",
        **dict.fromkeys(("TEMP", "TMP", "TMPDIR"), str(TMP)),
        "PIP_CACHE_DIR": str(TMP / "pip-cache"),
    }


def arquivos_do_projeto():
    """Versionados e novos não ignorados; arquivos .env nunca são abertos."""
    comando = ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"]
    saida = subprocess.run(comando, cwd=RAIZ, check=True, capture_output=True).stdout
    return [
        nome
        for nome in saida.decode().split("\0")
        if nome and not Path(nome).name.startswith(".env") and (RAIZ / nome).is_file()
    ]


def passos():
    yield "ruff check", ["ruff", "check"]
    yield "ruff format --check", ["ruff", "format", "--check"]
    # --no-verify: sem ele, o detect-secrets envia o achado ao provedor para validar
    yield (
        "segredos",
        [
            "detect_secrets.pre_commit_hook",
            "--no-verify",
            "--baseline",
            LINHA_DE_BASE,
            *arquivos_do_projeto(),
        ],
    )
    yield (
        "vulnerabilidades",
        # aceite de risco registrado em specs/ops/aceite-cve-pillow (vence 2027-01-22):
        # sem versao corrigida do Pillow no PyPI; D4 e D5 fecham as portas da exploracao
        [
            "pip_audit",
            "--strict",
            "--progress-spinner=off",
            f"--cache-dir={TMP / 'pip-audit-cache'}",
            "--ignore-vuln",
            "CVE-2026-137940",
            "--requirement=requirements-lock.txt",
        ],
    )
    yield "pytest", ["pytest"]


def main() -> int:
    env = ambiente()
    for nome, argumentos in passos():
        print(f"== {nome}", flush=True)
        comando = [sys.executable, "-m", *argumentos]
        codigo = subprocess.run(comando, cwd=RAIZ, env=env, check=False).returncode
        if codigo:
            print(f"HARNESS VERMELHO: {nome}")
            return codigo
    print("HARNESS VERDE")
    return 0


if __name__ == "__main__":
    sys.exit(main())
