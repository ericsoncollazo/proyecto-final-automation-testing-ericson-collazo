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


@pytest.mark.ui
def test_clave_incorrecta_muestra_mensaje_de_error(navegador):
    """Una clave incorrecta muestra el aviso de credenciales inválidas."""
    pagina = PaginaInicioSesion(navegador)
    pagina.abrir()
    pagina.iniciar_sesion("standard_user", "clave_incorrecta")

    assert pagina.mensaje_error() == (
        "Epic sadface: Username and password do not match any user in this service"
    )


@pytest.mark.ui
def test_usuario_vacio_muestra_mensaje_requerido(navegador):
    """Un usuario vacío muestra el aviso de campo obligatorio."""
    pagina = PaginaInicioSesion(navegador)
    pagina.abrir()
    pagina.iniciar_sesion("", "secret_sauce")

    assert pagina.mensaje_error() == "Epic sadface: Username is required"


@pytest.mark.ui
def test_clave_vacia_muestra_mensaje_requerido(navegador):
    """Una clave vacía muestra el aviso de campo obligatorio."""
    pagina = PaginaInicioSesion(navegador)
    pagina.abrir()
    pagina.iniciar_sesion("standard_user", "")

    assert pagina.mensaje_error() == "Epic sadface: Password is required"

