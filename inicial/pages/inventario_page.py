"""Pantalla de productos (catálogo)."""
from playwright.sync_api import Page

from pages.componentes.encabezado import Encabezado


class InventarioPage:
    def __init__(self, page: Page):
        self.page = page
        self.encabezado = Encabezado(page)
        self.titulo = page.get_by_test_id("title")
        self.selector_orden = page.get_by_test_id("product-sort-container")
        self.nombres = page.get_by_test_id("inventory-item-name")
        self.precios = page.get_by_test_id("inventory-item-price")

    def agregar_al_carrito(self, nombre_producto: str) -> None:
        # El data-test del botón es "add-to-cart-" + nombre en minúsculas con guiones.
        id_producto = nombre_producto.lower().replace(" ", "-")
        self.page.get_by_test_id(f"add-to-cart-{id_producto}").click()

    def ordenar_por(self, criterio: str) -> None:
        """criterio: 'az', 'za', 'lohi' o 'hilo' (valores de la lista del sitio)."""
        self.selector_orden.select_option(criterio)
