from selenium import webdriver
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.catalogo_page import CatalogoPage

from pages.login_pages import loginPage



@pytest.mark.parametrize("username, password", [("standard_user", "secret_sauce")])
def test_catalogo(login_in_driver, username, password):
    
    try:
        driver = login_in_driver
        
        loginPage(driver).login_completo(username, password)
        
        catalogo_page = CatalogoPage(driver)
        
        assert driver.title == "Swag Labs"
        

        # Espera a que cargue la página de inventario
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

        # Validar título de la página
        titulo = driver.find_element(By.CLASS_NAME, "title").text
        assert titulo == "Products"

        # Validar presencia de al menos un producto
        
        assert len(catalogo_page.obtener_todos_los_productos()) > 0, "El catalogo esta vacio."
        
        # Verificar vacio el carrito al inicio
        assert catalogo_page.obtener_conteo_carrito() == 0, "El carrito no esta vacio al iniciar."
        
        # Agregar el primer producto
        catalogo_page.agregar_primer_producto()
        
        assert catalogo_page.obtener_conteo_carrito() == 1, "El contador del carrito no se actualizo correctamente."


    except Exception as e:
        print(f"Error en test_inventory: {e}")
        raise 
    finally:
        driver.quit()
