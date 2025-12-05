import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_pages import loginPage
from utils.datos import leer_datos_csv

from utils.logger import logger

#Parametrizacion 

@pytest.mark.parametrize("username, password,debe_funcionar",leer_datos_csv("datos/data_login.csv")
    # ("standard_user", "secret_sauce",True),
    # ("admin", "1234",False)
)

def test_login(login_in_driver, username, password, debe_funcionar):
    logger.info(f"Iniciando test de login con usuario: {username} y password: {password}")
    try: 
        driver = login_in_driver
        
        loginPage(driver).login_completo(username, password)

        # Validar URL y texto
        if debe_funcionar == True:
            logger.info("Verificando que el login fue exitoso.")
            assert "inventory.html" in driver.current_url
            assert "Products" in driver.find_element(By.CLASS_NAME, "title").text
        else:
            mensaje_error = loginPage(driver).obtener_error()
            assert "Epic sadface: Username and password do not match any user in this service" in mensaje_error, "El mensaje de error no coincide con el esperado."
            logger.info("Verificando que el login falló correctamente.")
    except Exception as e:
        print(f"Test failed: {e}")
    finally:
        driver.quit()

