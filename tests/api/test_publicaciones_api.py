"""Casos API para el servicio de prueba JSONPlaceholder."""

import pytest
import requests


URL_BASE = "https://jsonplaceholder.typicode.com"
TIEMPO_ESPERA = 10


@pytest.mark.api
def test_consultar_publicacion_existente():
    """La consulta de una publicación existente devuelve sus datos."""
    respuesta = requests.get(
        f"{URL_BASE}/posts/1",
        timeout=TIEMPO_ESPERA,
    )

    assert respuesta.status_code == 200
    publicacion = respuesta.json()
    assert publicacion["id"] == 1
    assert publicacion["userId"] == 1
    assert publicacion["title"]
    assert publicacion["body"]


@pytest.mark.api
def test_crear_publicacion_devuelve_datos_enviados():
    """La creación devuelve una publicación con los datos enviados."""
    datos = {
        "userId": 1,
        "title": "Publicación de prueba automatizada",
        "body": "Contenido de prueba para validar la respuesta de la API.",
    }

    respuesta = requests.post(
        f"{URL_BASE}/posts",
        json=datos,
        timeout=TIEMPO_ESPERA,
    )

    assert respuesta.status_code == 201
    publicacion = respuesta.json()
    assert publicacion["id"] == 101
    assert publicacion["userId"] == datos["userId"]
    assert publicacion["title"] == datos["title"]
    assert publicacion["body"] == datos["body"]


@pytest.mark.api
def test_eliminar_publicacion_devuelve_respuesta_vacia():
    """La eliminación simulada devuelve un objeto vacío."""
    respuesta = requests.delete(
        f"{URL_BASE}/posts/1",
        timeout=TIEMPO_ESPERA,
    )

    assert respuesta.status_code == 200
    assert respuesta.json() == {}

