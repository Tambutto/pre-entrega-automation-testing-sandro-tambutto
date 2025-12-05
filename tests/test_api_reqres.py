import requests 
import pytest
from utils.logger import logger

# Obteneer usuario

def test_get_user(url_base, header_request):
    logger.info("Iniciando test para obtener usuario con ID 2")
    response = requests.get(f"{url_base}/2", headers=header_request)
    
    logger.info(f"status code recibido: {response.status_code}")
    assert response.status_code == 200
    
    data = response.json()
    
    logger.info(f"Validando que el ID del usuario es 2  ")
    assert data["data"]["id"] == 2
    
# Crear usuario

def test_create_user(url_base, header_request):
    payload= {
        "name": "Sandro",
        "job": "Estudent"
    }
    response =  requests.post(url_base, headers=header_request, json=payload)
    
    assert response.status_code == 201 
    
    data = response.json()
    
    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]
    
#Eliminar usuario

def test_delete_user(url_base, header_request):
    response = requests.delete(f"{url_base}/2", headers=header_request)
    
    assert response.status_code == 204