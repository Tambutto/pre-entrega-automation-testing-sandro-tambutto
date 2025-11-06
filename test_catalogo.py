from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_catalogo():
    driver = webdriver.Chrome()
    driver.get("https://www.saucedemo.com/")

    # Login
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "user-name")))
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()

    # Espera a que cargue la página de inventario
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

    # Validar título de la página
    titulo = driver.find_element(By.CLASS_NAME, "title").text
    assert titulo == "Products"

    # Validar presencia de al menos un producto
    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

    # Listar nombre y precio del primer producto
    primer_producto = productos[0]
    nombre = primer_producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = primer_producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"🛒 Primer producto: {nombre} - Precio: {precio}")

    # Validar elementos importantes de la interfaz
    assert driver.find_element(By.ID, "react-burger-menu-btn")  # menú lateral
    assert driver.find_element(By.CLASS_NAME, "product_sort_container")  # filtros

    driver.quit()
