"""Pantalla de resumen de la compra (Checkout: Overview)."""
from playwright.sync_api import Page

from pages.checkout_completo_page import CheckoutCompletoPage


class CheckoutResumenPage:
    def __init__(self, page: Page):
        self.page = page
        self.total = page.get_by_test_id("total-label")
        self.boton_finalizar = page.get_by_test_id("finish")

    def finalizar(self) -> CheckoutCompletoPage:
        self.boton_finalizar.click()
        return CheckoutCompletoPage(self.page)
