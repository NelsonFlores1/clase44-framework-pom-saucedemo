import pytest
from playwright.sync_api import Page, expect

from datos import ESTANDAR
from pages.login_page import LoginPage


@pytest.mark.parametrize("criterio, primero, ultimo", [
    ("az", "Sauce Labs Backpack", "Test.allTheThings() T-Shirt (Red)"),
    ("za", "Test.allTheThings() T-Shirt (Red)", "Sauce Labs Backpack"),
])
def test_ordenar_por_nombre(page: Page, criterio, primero, ultimo):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)

    inventario.ordenar_por(criterio)

    expect(inventario.nombres.first).to_have_text(primero)
    expect(inventario.nombres.last).to_have_text(ultimo)


@pytest.mark.parametrize("criterio, primero, ultimo", [
    ("lohi", "$7.99", "$49.99"),
    ("hilo", "$49.99", "$7.99"),
])
def test_ordenar_por_precio(page: Page, criterio, primero, ultimo):
    inventario = LoginPage(page).abrir().iniciar_sesion(ESTANDAR.nombre, ESTANDAR.clave)

    inventario.ordenar_por(criterio)

    expect(inventario.precios.first).to_have_text(primero)
    expect(inventario.precios.last).to_have_text(ultimo)