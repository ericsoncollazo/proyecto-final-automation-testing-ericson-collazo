"""Acciones y verificaciones de la página de inicio de sesión."""

from selenium.webdriver.common.by import By


class PaginaInicioSesion:
    """Representa la página de acceso de SauceDemo."""

    URL = "https://www.saucedemo.com/"
    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_CLAVE = (By.ID, "password")
    BOTON_INGRESAR = (By.ID, "login-button")
    TITULO_INVENTARIO = (By.CSS_SELECTOR, ".title")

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
        llego_al_inventario = self.navegador.current_url.endswith("/inventory.html")
        muestra_titulo = (
            self.navegador.find_element(*self.TITULO_INVENTARIO).text == "Products"
        )
        return llego_al_inventario and muestra_titulo
