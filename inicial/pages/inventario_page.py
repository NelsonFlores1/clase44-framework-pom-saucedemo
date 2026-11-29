
from playwright.sync_api import Page

class InventarioPage:
    def __init__(self, page: Page):
        self.page = page
        self.add_to_cart_sauce_labs_backpack = page.get_by_test_id("add-to-cart-sauce-labs-backpack")
        self.add_to_cart_sauce_labs_bolt_tshirt = page.get_by_test_id("dd-to-cart-sauce-labs-bolt-t-shirt")

    def agregar_al_carrito_el_producto_sauce_labs_backpack(self) -> None:
        self.add_to_cart_sauce_labs_backpack.click()

    def agregar_al_carrito_el_producto_sauce_labs_bolt_tshirt(self) -> None:
        self.add_to_cart_sauce_labs_bolt_tshirt.click()
        