"""Pantalla final de la compra (Checkout: Complete)."""
from playwright.sync_api import Page

class CheckoutCompletoPage:
    def __init__(self, page: Page):
        self.page = page
        self.titulo = page.get_by_test_id("complete-header")