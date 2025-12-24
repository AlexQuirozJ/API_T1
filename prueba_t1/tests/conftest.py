# tests/conftest.py

import pytest
from fastapi.testclient import TestClient
from bson import ObjectId
import mongomock

mock_client = mongomock.MongoClient()
db = mock_client.db

import app.database as database_module

database_module.clientes = db.clientes
database_module.tarjetas = db.tarjetas
database_module.cobros = db.cobros


from app.main import app
from app.routes import clientes as clientes_module
from app.routes import tarjetas as tarjetas_module
from app.routes import cobros as cobros_module


clientes_module.clientes = db.clientes
tarjetas_module.tarjetas = db.tarjetas
cobros_module.cobros = db.cobros


@pytest.fixture(scope="session")
def client():
    return TestClient(app)


@pytest.fixture(autouse=True)
def limpiar_db():
    db.clientes.delete_many({})
    db.tarjetas.delete_many({})
    db.cobros.delete_many({})


@pytest.fixture
def cliente_test():
    cliente_id = ObjectId()

    cliente = {
        "_id": cliente_id,
        "id": str(cliente_id),
        "nombre": "Cliente Test",
        "email": "test@test.com",
        "telefono": "5550001111",
        "created_at": None,
        "updated_at": None
    }

    db.clientes.insert_one(cliente)
    return cliente


@pytest.fixture
def tarjeta_test(cliente_test):
    pan_valido = "4111111111111112" 
    tarjeta_id = ObjectId()

    tarjeta = {
        "_id": tarjeta_id,
        "cliente_id": cliente_test["id"],
        "bin": pan_valido[:6],
        "last4": pan_valido[-4:],
        "pan_masked": "************" + pan_valido[-4:],
        "alias": "Tarjeta Test",
        "marca": "VISA",
        "created_at": None,
        "updated_at": None
    }

    db.tarjetas.insert_one(tarjeta)
    tarjeta["id"] = str(tarjeta_id)
    return tarjeta

