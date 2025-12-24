import pytest
from bson import ObjectId
from app.routes import tarjetas as tarjetas_module

VALID_PAN = "4111111111111111" 
INVALID_PAN = "1234567890123456"  

def test_crear_tarjeta(client, cliente_test):
    response = client.post("/tarjetas", json={
        "cliente_id": cliente_test["id"],
        "pan": VALID_PAN
    })
    assert response.status_code == 200
    data = response.json()
    assert "id" in data

def test_obtener_tarjeta(client, cliente_test):
    response = client.post("/tarjetas", json={
        "cliente_id": cliente_test["id"],
        "pan": VALID_PAN
    })
    tarjeta_id = response.json()["id"]
    response = client.get(f"/tarjetas/{tarjeta_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == tarjeta_id
    assert data["cliente_id"] == cliente_test["id"]
    assert data["last4"] == VALID_PAN[-4:]

def test_actualizar_tarjeta(client, cliente_test):
    response = client.post("/tarjetas", json={
        "cliente_id": cliente_test["id"],
        "pan": VALID_PAN
    })
    tarjeta_id = response.json()["id"]
    response = client.put(f"/tarjetas/{tarjeta_id}", json={
        "alias": "Mi Tarjeta",
        "marca": "MASTERCARD"
    })
    assert response.status_code == 200
    assert response.json()["msg"] == "Tarjeta actualizada"

    tarjeta = tarjetas_module.tarjetas.find_one({"_id": ObjectId(tarjeta_id)})
    assert tarjeta["alias"] == "Mi Tarjeta"
    assert tarjeta["marca"] == "MASTERCARD"

def test_eliminar_tarjeta(client, cliente_test):
    response = client.post("/tarjetas", json={
        "cliente_id": cliente_test["id"],
        "pan": VALID_PAN
    })
    tarjeta_id = response.json()["id"]
    response = client.delete(f"/tarjetas/{tarjeta_id}")
    assert response.status_code == 200
    assert response.json()["msg"] == "Tarjeta eliminada"

    tarjeta = tarjetas_module.tarjetas.find_one({"_id": ObjectId(tarjeta_id)})
    assert tarjeta is None

def test_crear_tarjeta_invalida(client, cliente_test):
    response = client.post("/tarjetas", json={
        "cliente_id": cliente_test["id"],
        "pan": INVALID_PAN
    })
    assert response.status_code == 400
    assert response.json()["detail"] == "Tarjeta inválida"
