
from playwright.sync_api import Page, expect

class CheckoutResumenPage:
    def __init__(self, page: Page):
        self.page = page
        self.etiqueta_total = page.locator(".summary_total_label")
        self.boton_finish = page.get_by_test_id("finish")

    def verificar_total(self, total_esperado: str) -> None:
        expect(self.etiqueta_total).to_have_text(total_esperado)

    def finalizar_compra(self) -> None:
        self.boton_finish.click()