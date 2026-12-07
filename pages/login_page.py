"""Acciones y verificaciones de la página de inicio de sesión."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class PaginaInicioSesion:
    """Representa la página de acceso de SauceDemo."""

    URL = "https://www.saucedemo.com/"
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_CLAVE = (By.ID, "password")
    BOTON_INGRESAR = (By.ID, "login-button")
    TITULO_INVENTARIO = (By.XPATH, "//*[normalize-space()='Products']")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, navegador):
        self.navegador = navegador

    def abrir(self):
        """Abre la página de SauceDemo."""
        self.navegador.get(self.URL)

    def iniciar_sesion(self, usuario, clave):
        """Completa las credenciales y envía el formulario."""
        self.navegador.find_element(*self.CAMPO_USUARIO).send_keys(usuario)
        self.navegador.find_element(*self.CAMPO_CLAVE).send_keys(clave)
        self.navegador.find_element(*self.BOTON_INGRESAR).click()

    def inicio_sesion_exitoso(self):
        """Indica si se abrió el inventario de productos."""
        def inventario_cargado(navegador):
            """Espera la ruta y el título visibles de inventario."""
            titulo_visible = any(
                elemento.text == "Products"
                for elemento in navegador.find_elements(*self.TITULO_INVENTARIO)
            )
            return navegador.current_url.endswith("/inventory.html") and titulo_visible

        return bool(WebDriverWait(self.navegador, 10).until(inventario_cargado))

    def mensaje_error(self):
        """Devuelve el mensaje que muestra SauceDemo cuando falla el acceso."""
        return self.navegador.find_element(*self.MENSAJE_ERROR).text
