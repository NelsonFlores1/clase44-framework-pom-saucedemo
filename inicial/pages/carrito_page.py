

from playwright.sync_api import Page

class CarritoPage:
    def __init__(self, page: Page):
        self.boton_checkout = page.get_by_test_id("checkout")

    def continuar_compra(self) -> None: # ir a la pagina checkout
        self.boton_checkout.click()
