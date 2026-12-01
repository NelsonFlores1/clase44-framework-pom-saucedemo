"""Flujo de negocio: compra completa, desde el inicio de sesión hasta la confirmación."""
from playwright.sync_api import Page

from datos import COMPRADOR, ESTANDAR, Usuario
from pages.checkout_completo_page import CheckoutCompletoPage
from pages.login_page import LoginPage


class CompraFlow:
    def __init__(self, page: Page):
        self.page = page

    def comprar(self, productos: list[str], usuario: Usuario = ESTANDAR) -> CheckoutCompletoPage:
        inventario = LoginPage(self.page).abrir().iniciar_sesion(usuario.nombre, usuario.clave)

        for producto in productos:
            inventario.agregar_al_carrito(producto)

        carrito = inventario.encabezado.abrir_carrito()
        datos_comprador = carrito.continuar_compra()
        resumen = datos_comprador.llenar(COMPRADOR)
        return resumen.finalizar()
