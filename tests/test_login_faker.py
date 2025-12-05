import pytest
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from faker import Faker

from pages.login_pages import loginPage

# Inicializamos faker
fake = Faker()

#Parametrizacion 

@pytest.mark.parametrize("username, password,debe_funcionar", [
    (fake.user_name(), fake.password(length=8,special_chars=True, lower_case=True,digits=True), False),  # Credenciales aleatorias - no debe funcionar
    (fake.user_name(), fake.password(), False)
]
)

def test_login(login_in_driver, username, password, debe_funcionar):
    try: 
        driver = login_in_driver
        loginPage(driver).login_completo(username, password)

        # Validar URL y texto
        if debe_funcionar == True:
            assert "inventory.html" in driver.current_url
            assert "Products" in driver.find_element(By.CLASS_NAME, "title").text
        else:
            mensaje_error = loginPage(driver).obtener_error()
            assert "Epic sadface: Username and password do not match any user in this service" in mensaje_error, "El mensaje de error no coincide con el esperado."
    except Exception as e:
        print(f"Test failed: {e}")
    finally:
        driver.quit()