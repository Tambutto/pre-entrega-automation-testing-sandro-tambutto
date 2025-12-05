from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException

class CatalogoPage:
    # Selectores
    _ITEMS = (By.CLASS_NAME, "inventory_item")
    _ADD_TO_CART_BUTTON = (By.CLASS_NAME, "btn_inventory")
    _CART_COUNT = (By.CLASS_NAME, "shopping_cart_badge")   # corregido: es class, no id
    _ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def obtener_todos_los_productos(self):
        self.wait.until(EC.visibility_of_all_elements_located(self._ITEMS))
        return self.driver.find_elements(*self._ITEMS)

    def obtener_nombres_productos(self):
        productos = self.driver.find_elements(*self._ITEM_NAME)
        return [producto.text for producto in productos]

    def agregar_primer_producto(self):
        productos = self.wait.until(EC.visibility_of_all_elements_located(self._ITEMS))
        primer_producto = productos[0]
        boton = primer_producto.find_element(*self._ADD_TO_CART_BUTTON)
        boton.click()
        return self

    def agregar_producto_por_nombre(self, nombre_producto):
        productos = self.obtener_todos_los_productos()
        for producto in productos:
            nombre = producto.find_element(*self._ITEM_NAME).text
            if nombre.strip().lower() == nombre_producto.strip().lower():
                boton = producto.find_element(*self._ADD_TO_CART_BUTTON)
                boton.click()
                return self
        raise Exception(f"No se encontró el producto {nombre_producto}")

    def abrir_carrito(self):
        self.wait.until(EC.element_to_be_clickable(self._CART_LINK)).click()
        return self

    def obtener_conteo_carrito(self):
        try:
            badge = self.driver.find_element(*self._CART_COUNT)
            return int(badge.text)
        except NoSuchElementException:
            return 0
        except TimeoutException:
            return 0
