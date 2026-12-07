"""Casos API para el servicio de prueba JSONPlaceholder."""

import json
from pathlib import Path

import pytest
import requests


URL_BASE = "https://jsonplaceholder.typicode.com"
TIEMPO_ESPERA = 10


def cargar_publicaciones():
    """Lee los casos de creación desde el archivo JSON del proyecto."""
    ruta_datos = (
        Path(__file__).resolve().parents[2] / "datos" / "publicaciones.json"
    )
    with ruta_datos.open(encoding="utf-8") as archivo:
        return json.load(archivo)["publicaciones"]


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
@pytest.mark.parametrize(
    "datos",
    cargar_publicaciones(),
    ids=["usuario-1", "usuario-2"],
)
def test_crear_publicacion_devuelve_datos_enviados(datos):
    """La creación devuelve una publicación con los datos enviados."""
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


@pytest.mark.api
def test_filtrar_publicaciones_por_usuario():
    """El filtro devuelve publicaciones del usuario solicitado."""
    respuesta = requests.get(
        f"{URL_BASE}/posts",
        params={"userId": 1},
        timeout=TIEMPO_ESPERA,
    )

    assert respuesta.status_code == 200
    publicaciones = respuesta.json()
    assert publicaciones
    assert all(publicacion["userId"] == 1 for publicacion in publicaciones)


@pytest.mark.api
def test_actualizar_publicacion_completa():
    """La actualización completa devuelve los campos enviados."""
    datos = {
        "id": 1,
        "userId": 1,
        "title": "Publicación actualizada completamente",
        "body": "Contenido actualizado para la prueba de API.",
    }

    respuesta = requests.put(
        f"{URL_BASE}/posts/1",
        json=datos,
        timeout=TIEMPO_ESPERA,
    )

    assert respuesta.status_code == 200
    publicacion = respuesta.json()
    assert publicacion == datos


@pytest.mark.api
def test_actualizar_titulo_de_publicacion():
    """La actualización parcial devuelve el nuevo título."""
    datos = {"title": "Título actualizado parcialmente"}

    respuesta = requests.patch(
        f"{URL_BASE}/posts/1",
        json=datos,
        timeout=TIEMPO_ESPERA,
    )

    assert respuesta.status_code == 200
    publicacion = respuesta.json()
    assert publicacion["id"] == 1
    assert publicacion["title"] == datos["title"]

