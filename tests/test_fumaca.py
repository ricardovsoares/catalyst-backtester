import importlib

import pytest


@pytest.mark.parametrize("modulo", ["pandas", "pyarrow", "streamlit"])
def test_importa(modulo):
    importlib.import_module(modulo)
