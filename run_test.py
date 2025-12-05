import pytest

# lista de archivos de pruebas aejecutar

test_files = [
    "tests/test_login.py",
    "tests/test_catalogo.py",
    "tests/test_carrito.py",
    "tests/test_carrito_json.py",
    "tests/test_api_reqres.py"
    
]

# Argumentos para ejecutar las pruebas: archivos + reporte HTML
pytest_args = test_files + ["--html=report.html", "--self-contained-html", "-v"]

pytest.main(pytest_args)