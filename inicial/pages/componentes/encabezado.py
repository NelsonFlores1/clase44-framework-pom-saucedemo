"""Componente Encabezado: la barra superior que repiten varias pantallas."""
from playwright.sync_api import Page

from pages.carrito_page import CarritoPage

class Encabezado:
    def __init__(self, page: Page):
        self.page = page
        self.link_carrito = page.get_by_test_id("shopping-cart-link")
        self.contador_carrito = page.get_by_test_id("shopping-cart-badge")

    def abrir_carrito(self) -> CarritoPage:
        self.link_carrito.click()
        return CarritoPage(self.page)