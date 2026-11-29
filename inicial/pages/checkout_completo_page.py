
from playwright.sync_api import Page

class CheckoutCompletoPage:
    def __init__(self, page: Page):
        self.page = page
        self.texto_confirmacion = page.locator(".complete-header")

    # def titulo(self) -> None: