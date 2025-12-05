from selenium.webdriver.common.by import By
from selenium import webdriver
import pytest

from pages.login_pages import loginPage

from pages.carrito_page import CarritoPage
from pages.catalogo_page import CatalogoPage

@pytest.mark.parametrize("username, password", [("standard_user", "secret_sauce")])
def test_carrito(login_in_driver,username, password):
    
        driver = login_in_driver
        
        loginPage(driver).login_completo(username, password)
        
        catalogo_page = CatalogoPage(driver)
        
        # Agregar un producto al carrito
        catalogo_page.agregar_primer_producto()
        
        # Abri el carrito
        catalogo_page.abrir_carrito()   
        
        # Validar el producto
        carritoPage = CarritoPage(driver)
        
        productos_en_carrito = carritoPage.obtener_productos_carrito()
        assert len(productos_en_carrito) == 1, "El carrito deberia tener un producto"
        # assert False,  "Fallo intencional para probar screenshot"
   