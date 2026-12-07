"""Casos iniciales de acceso a SauceDemo."""

import pytest

from pages.login_page import PaginaInicioSesion


@pytest.mark.ui
def test_usuario_estandar_inicia_sesion(navegador):
    """El usuario estándar puede ingresar y ver el inventario."""
    pagina = PaginaInicioSesion(navegador)
    pagina.abrir()
    pagina.iniciar_sesion("standard_user", "secret_sauce")

    assert pagina.inicio_sesion_exitoso(), (
        "Se esperaba llegar al inventario después de iniciar sesión."
    )


@pytest.mark.ui
def test_usuario_bloqueado_no_inicia_sesion(navegador):
    """El usuario bloqueado recibe un mensaje y no accede al inventario."""
    pagina = PaginaInicioSesion(navegador)
    pagina.abrir()
    pagina.iniciar_sesion("locked_out_user", "secret_sauce")

    assert pagina.mensaje_error() == (
        "Epic sadface: Sorry, this user has been locked out."
    )
