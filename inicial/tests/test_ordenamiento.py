from playwright.sync_api import Page, expect

from datos import ESTANDAR
from pages.login_page import LoginPage


def test_ordenar_nombre_ascendente(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    expect(inventario.titulo).to_have_text("Products")

    inventario.ordenar_por("az")

    nombres = inventario.nombres.all_text_contents()
    assert nombres == sorted(nombres)


def test_ordenar_nombre_descendente(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    expect(inventario.titulo).to_have_text("Products")

    inventario.ordenar_por("za")

    nombres = inventario.nombres.all_text_contents()
    assert nombres == sorted(nombres, reverse=True)


def test_ordenar_precio_ascendente(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    expect(inventario.titulo).to_have_text("Products")

    inventario.ordenar_por("lohi")

    textos = inventario.precios.all_text_contents()
    precios = [float(texto.replace("$", "")) for texto in textos]
    assert precios == sorted(precios)


def test_ordenar_precio_descendente(page: Page):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)
    expect(inventario.titulo).to_have_text("Products")

    inventario.ordenar_por("hilo")

    textos = inventario.precios.all_text_contents()
    precios = [float(texto.replace("$", "")) for texto in textos]
    assert precios == sorted(precios, reverse=True)