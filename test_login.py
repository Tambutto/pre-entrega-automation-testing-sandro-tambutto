from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login():
    # Inicializar el navegador
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")

    # Espera explícita para el campo de usuario
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, "user-name"))
    )

    # Ingresar credenciales
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Espera explícita para la página de inventario
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "title"))
    )

    # Validar URL y texto
    assert "inventory.html" in driver.current_url
    assert "Products" in driver.find_element(By.CLASS_NAME, "title").text

    driver.quit()
