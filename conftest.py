"""Configuración y recursos compartidos para las pruebas."""

import base64
import logging
import re
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver


RUTA_PROYECTO = Path(__file__).resolve().parent
RUTA_CAPTURAS = RUTA_PROYECTO / "screenshots"
RUTA_LOG = RUTA_PROYECTO / "logs" / "ejecucion.log"

RUTA_CAPTURAS.mkdir(parents=True, exist_ok=True)
RUTA_LOG.parent.mkdir(parents=True, exist_ok=True)

logger = logging.getLogger("framework")
logger.setLevel(logging.INFO)
logger.propagate = False

if not logger.handlers:
    manejador = logging.FileHandler(RUTA_LOG, encoding="utf-8")
    formato = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )
    manejador.setFormatter(formato)
    logger.addHandler(manejador)


@pytest.fixture
def navegador(request):
    """Inicia Chrome para una prueba y lo cierra al terminar."""
    opciones = webdriver.ChromeOptions()
    opciones.add_argument("--window-size=1440,900")

    controlador = webdriver.Chrome(options=opciones)
    request.node.navegador = controlador
    try:
        yield controlador
    finally:
        controlador.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Registra cada resultado y adjunta capturas cuando falla una prueba UI."""
    resultado = yield
    reporte = resultado.get_result()

    if reporte.when != "call":
        return

    logger.info("%s | %s", reporte.nodeid, reporte.outcome.upper())

    if reporte.failed and hasattr(item, "navegador"):
        try:
            imagen = item.navegador.get_screenshot_as_png()
            nombre = re.sub(r"[^A-Za-z0-9_.-]+", "_", item.nodeid)
            (RUTA_CAPTURAS / f"{nombre}.png").write_bytes(imagen)

            extras = getattr(reporte, "extras", [])
            imagen_base64 = base64.b64encode(imagen).decode("ascii")
            extras.append(
                pytest_html.extras.png(imagen_base64, name="Captura de pantalla")
            )
            reporte.extras = extras
        except Exception:
            logger.exception("No se pudo guardar la captura de %s", reporte.nodeid)


def pytest_html_report_title(report):
    """Asigna un título en español al informe HTML."""
    report.title = "Reporte de pruebas de automatización"
