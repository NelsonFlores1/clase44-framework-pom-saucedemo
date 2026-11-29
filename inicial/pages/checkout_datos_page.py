
from playwright.sync_api import Page

class CheckoutDatosPage:
    def __init__(self, page: Page):
        self.page = page
        self.campo_first_name = page.get_by_test_id("first-name")
        self.campo_last_name = page.get_by_test_id("last-name")
        self.campo_postal_code = page.get_by_test_id("postal-code")
        self.boton_continue = page.get_by_test_id("continue")

    # def llenar(self) -> None:
        # logica para llenar el formulario