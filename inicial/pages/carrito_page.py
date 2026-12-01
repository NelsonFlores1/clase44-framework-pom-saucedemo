"""Pantalla del carrito de compras."""
from playwright.sync_api import Page

from pages.checkout_datos_page import CheckoutDatosPage

class CarritoPage:
    def __init__(self, page: Page):
        self.page = page
        self.boton_checkout = page.get_by_test_id("checkout")

    def continuar_compra(self) -> CheckoutDatosPage:
        self.boton_checkout.click()
        return CheckoutDatosPage(self.page)
