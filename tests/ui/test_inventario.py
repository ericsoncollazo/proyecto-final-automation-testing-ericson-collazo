"""Casos UI para el inventario de SauceDemo."""

import pytest

from pages.inventory_page import PaginaInventario
from pages.login_page import PaginaInicioSesion


def iniciar_sesion_estandar(navegador):
    """Ingresa con el usuario estándar y devuelve la página de inventario."""
    pagina_inicio = PaginaInicioSesion(navegador)
    pagina_inicio.abrir()
    pagina_inicio.iniciar_sesion("standard_user", "secret_sauce")
    return PaginaInventario(navegador)


@pytest.mark.ui
def test_inventario_muestra_mochila(navegador):
    """El inventario incluye la mochila Sauce Labs."""
    inventario = iniciar_sesion_estandar(navegador)

    assert "Sauce Labs Backpack" in inventario.nombres_productos()


@pytest.mark.ui
def test_agregar_mochila_actualiza_carrito(navegador):
    """Al agregar la mochila, la insignia del carrito muestra una unidad."""
    inventario = iniciar_sesion_estandar(navegador)
    inventario.agregar_mochila_al_carrito()

    assert inventario.cantidad_en_carrito() == "1"

