

from playwright.sync_api import Page

class Encabezado:
    def __init__(self, page: Page):
        self.page = page
        self.link_carrito = page.locator('[data-test="shopping-cart-link"]')

    def ir_al_carrito(self) -> None:
        self.link_carrito.click()
