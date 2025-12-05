from selenium.webdriver.common.by import By
from selenium import webdriver
import pytest
from pages.carrito_page import CarritoPage
from pages.catalogo_page import CatalogoPage
from utils.lector_json import leer_json
from pages.login_pages import loginPage

RUTA_JSON = "datos/productos.json"

@pytest.mark.parametrize("username, password", [("standard_user", "secret_sauce")])
@pytest.mark.parametrize("nombre_producto",leer_json(RUTA_JSON))
def test_carrito_json(login_in_driver,username, password,nombre_producto):
    try:
        driver = login_in_driver
        
        loginPage(driver).login_completo(username, password)
        catalogo_page = CatalogoPage(driver)
        
        # Agregar un producto al carrito
        catalogo_page.agregar_producto_por_nombre(nombre_producto)
        
        # Abri el carrito
        catalogo_page.abrir_carrito()   
        
        # Validar el producto
        carritoPage = CarritoPage(driver)
        
        assert carritoPage.obtener_nombre_productos_carrito() == nombre_producto, f"El producto en el carrito deberia ser {nombre_producto}"
    
    except Exception as e:
        print(f"Error en test_cart: {e}")
        raise
    finally:
        driver.quit()
            