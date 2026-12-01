"""Pantalla de datos del comprador (Checkout: Your Information)."""
from playwright.sync_api import Page

from datos import Comprador
from pages.checkout_resumen_page import CheckoutResumenPage

class CheckoutDatosPage:
    def __init__(self, page: Page):
        self.page = page
        self.campo_nombre = page.get_by_test_id("firstName")
        self.campo_apellido = page.get_by_test_id("lastName")
        self.campo_codigo_postal = page.get_by_test_id("postalCode")
        self.boton_continuar = page.get_by_test_id("continue")

    def llenar(self, comprador: Comprador) -> CheckoutResumenPage:
        self.campo_nombre.fill(comprador.nombre)
        self.campo_apellido.fill(comprador.apellido)
        self.campo_codigo_postal.fill(comprador.codigo_postal)
        self.boton_continuar.click()
        return CheckoutResumenPage(self.page)

    