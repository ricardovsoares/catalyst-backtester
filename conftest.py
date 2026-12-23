"""Temporários do pytest em tmp/pytest (specs/ops/rotina-ajuste, D4)."""

from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent


def preparar(config, raiz):
    (raiz / "tmp").mkdir(exist_ok=True)
    config.option.basetemp = config.option.basetemp or str(raiz / "tmp" / "pytest")


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config):
    preparar(config, RAIZ)
