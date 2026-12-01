from playwright.sync_api import Page, expect

from flows.compra_flow import CompraFlow


def test_compra_completa(page: Page):
    completo = CompraFlow(page).comprar(["Sauce Labs Backpack", "Sauce Labs Bolt T-Shirt"])

    expect(completo.titulo).to_have_text("Thank you for your order!")
