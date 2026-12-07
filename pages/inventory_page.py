"""Acciones y verificaciones de la página de inventario."""

from selenium.webdriver.common.by import By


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
        elementos = self.navegador.find_elements(*self.NOMBRES_PRODUCTOS)
        return [elemento.text for elemento in elementos]

    def agregar_mochila_al_carrito(self):
        """Agrega la mochila Sauce Labs al carrito."""
        self.navegador.find_element(*self.BOTON_AGREGAR_MOCHILA).click()

    def cantidad_en_carrito(self):
        """Devuelve el número que aparece en la insignia del carrito."""
        return self.navegador.find_element(*self.INSIGNIA_CARRITO).text
