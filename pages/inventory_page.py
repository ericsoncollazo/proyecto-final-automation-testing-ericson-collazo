"""Acciones y verificaciones de la página de inventario."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class PaginaInventario:
    """Representa el inventario de productos de SauceDemo."""

    NOMBRES_PRODUCTOS = (By.CSS_SELECTOR, ".inventory_item_name")
    BOTON_AGREGAR_MOCHILA = (
        By.XPATH,
        "//*[contains(@class, 'inventory_item_name') "
        "and normalize-space()='Sauce Labs Backpack']"
        "/ancestor::*[.//button][1]//button",
    )
    INSIGNIA_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")

    def __init__(self, navegador):
        self.navegador = navegador

    def nombres_productos(self):
        """Devuelve los nombres visibles en el inventario."""
        elementos = WebDriverWait(self.navegador, 10).until(
            EC.presence_of_all_elements_located(self.NOMBRES_PRODUCTOS)
        )
        return [elemento.text for elemento in elementos]

    def agregar_mochila_al_carrito(self):
        """Agrega la mochila Sauce Labs al carrito."""
        boton = WebDriverWait(self.navegador, 10).until(
            EC.element_to_be_clickable(self.BOTON_AGREGAR_MOCHILA)
        )
        boton.click()

    def cantidad_en_carrito(self):
        """Devuelve el número que aparece en la insignia del carrito."""
        insignia = WebDriverWait(self.navegador, 10).until(
            EC.visibility_of_element_located(self.INSIGNIA_CARRITO)
        )
        return insignia.text
