
"""Caso de demostración que falla para comprobar la captura de pantalla."""

import pytest

from pages.inventory_page import PaginaInventario
from pages.login_page import PaginaInicioSesion


@pytest.mark.ui
def test_demostracion_fallo_guarda_captura(navegador):
    """Una aserción fallida en el inventario debe generar una captura."""
    pagina_inicio = PaginaInicioSesion(navegador)
    pagina_inicio.abrir()
    pagina_inicio.iniciar_sesion("standard_user", "secret_sauce")
    inventario = PaginaInventario(navegador)

    assert "Producto inexistente" in inventario.nombres_productos()


@pytest.mark.ui
def test_demostracion_segundo_fallo_guarda_captura(navegador):
    """Una cantidad esperada incorrecta también debe generar una captura."""
    pagina_inicio = PaginaInicioSesion(navegador)
    pagina_inicio.abrir()
    pagina_inicio.iniciar_sesion("standard_user", "secret_sauce")
    inventario = PaginaInventario(navegador)
    inventario.agregar_mochila_al_carrito()

    assert inventario.cantidad_en_carrito() == "99"
