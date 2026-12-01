from playwright.sync_api import Page, expect

from datos import ESTANDAR
from pages.login_page import LoginPage


def test_contador_sube_al_agregar_productos(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)

    inventario.agregar_al_carrito("Sauce Labs Backpack")
    expect(inventario.encabezado.contador_carrito).to_have_text("1")

    inventario.agregar_al_carrito("Sauce Labs Bike Light")
    expect(inventario.encabezado.contador_carrito).to_have_text("2")