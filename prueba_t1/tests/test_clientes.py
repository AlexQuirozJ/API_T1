import pytest
from bson import ObjectId
from app.routes import clientes as clientes_module


def test_crear_cliente(client):
    response = client.post("/clientes", json={
        "nombre": "Juan Pérez",
        "email": "juan@test.com",
        "telefono": "5551234567"
    })
    assert response.status_code == 200
    assert "id" in response.json()

def test_obtener_cliente(client):
    response = client.post("/clientes", json={
        "nombre": "Ana Gómez",
        "email": "ana@test.com",
        "telefono": "5557654321"
    })
    cliente_id = response.json()["id"]

    response = client.get(f"/clientes/{cliente_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["nombre"] == "Ana Gómez"

def test_actualizar_cliente(client):
    response = client.post("/clientes", json={
        "nombre": "Carlos",
        "email": "carlos@test.com",
        "telefono": "5550001111"
    })
    cliente_id = response.json()["id"]

    response = client.put(f"/clientes/{cliente_id}", json={"telefono": "5559998888"})
    assert response.status_code == 200
    assert response.json()["msg"] == "Cliente actualizado"

def test_eliminar_cliente(client):
    response = client.post("/clientes", json={
        "nombre": "Lucía",
        "email": "lucia@test.com",
        "telefono": "5552223333"
    })
    cliente_id = response.json()["id"]

    response = client.delete(f"/clientes/{cliente_id}")
    assert response.status_code == 200
    assert response.json()["msg"] == "Cliente eliminado"
