"""Configuración y recursos compartidos para las pruebas."""

import pytest
from selenium import webdriver


@pytest.fixture
def navegador():
    """Inicia Chrome para una prueba y lo cierra al terminar."""
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--window-size=1440,900")

    controlador = webdriver.Chrome(options=opciones)
    try:
        yield controlador
    finally:
        controlador.quit()
