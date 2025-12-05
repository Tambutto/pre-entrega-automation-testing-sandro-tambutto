# 🧪 Automatización de Sauce Demo con Selenium y Pytest

## 🎯 Propósito del proyecto

Automatizar pruebas funcionales en el sitio [saucedemo.com](https://www.saucedemo.com), incluyendo login, navegación de catálogo, gestión de carrito y validaciones de interfaz.

## 🛠️ Tecnologías utilizadas

- Python 3.x
- Selenium WebDriver
- Pytest
- pytest-html (para reportes)
- ChromeDriver
- Faker
- CSC / JSOM
- Request

## Reportes y logs

El proyecto genera tres tipos principales de resultdos durante la ejecucion de las pruebas:
**reporte HTML**, **Capturas de pantalla**, **Archivo de log**

### Reporte HTML
Se genera un reporte HTML detallado con el nombre de ```reporte.html``` en la **carpeta raiz** del proyecto.

### Logs de ejecucion
Tambien se genera un log con informacion detallada de toda la ejecucion de las pruebas en la siguiente ubicacion:
```logs/suite.log```

### Capturas de pantallas

Se realizan capturas de pantalla por cada test que haya fallado y se encuentran en la siguente ubicacion: ```reports/screens/```

## Ejecutar todas la pruebas
Para iniciar la ejecucion de las pruebas debes ejecutar el siguiente linea:

```bash
python -m run_test.py
```

## ¿Como interpretar los reportes?
- Al ejecutar el `run_test.py`, se genera un archivo HTML en la carpeta raiz.
- El reporte incluye:
    - Lista completa de test ejecutados
    - El estado de cada prueba
    - La duracion de cada test
    - Las capturas de pantalla para pruebas fallidas

## Pruebas incluidas

- Login exitoso y fallido
- Login exitoso y fallido usando faker
- Comportamiento de la pagina de inventario
- Comportamiento de la pagina del carrito
- API (Reqres): GET users, POST create user, DELETE user, validaciones de codigo HTTP, validaciones de estructura JSON

## Manejo de datos de prueba
- En la carpeta `datos` se incluyen archivos como:
 - `data_login.csv` -> datos de usuarios validos o invalidos
 - `productos.json` -> datos de productos para validacion 

 ### Conclusion
 Este proyecto ofrece una estructura organizada y escalable para automatizar pruebas de API utilizanzo Python y Pytest
 Incluye un flujo simple de ejecucion mediante el archivo de `run_test.py`, generacion automatica de reporte HTML facilitando el analisis de las pruebas.

 La arquitectura del proyecto esta pensada para agregar nuevos casos de prueba y configuraciones sin modificar el nucleo del proyecto, manteniendo buenas practicas y permitiendo su escalabilidad en el tiempo.

## ⚙️ Instalación de dependencias

```bash
pip install -r requirements.txt
