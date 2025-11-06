from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_carrito():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")

    # Login
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "user-name")))
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Espera a que cargue la página de inventario
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

    # Agregar el primer producto al carrito
    primer_producto = driver.find_elements(By.CLASS_NAME, "inventory_item")[0]
    boton_agregar = primer_producto.find_element(By.TAG_NAME, "button")
    nombre_producto = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    boton_agregar.click()

    # Verificar que el contador del carrito se actualice
    WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.CLASS_NAME, "shopping_cart_badge"), "1")
    )

    # Navegar al carrito
    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()

    # Verificar que el producto esté en el carrito
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CLASS_NAME, "cart_item"))
    )
    producto_en_carrito = driver.find_element(By.CLASS_NAME, "inventory_item_name").text
    assert nombre_producto == producto_en_carrito

    driver.quit()
