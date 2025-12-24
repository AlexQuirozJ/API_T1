from bson import ObjectId


def test_crear_cobro_aprobado(client, cliente_test, tarjeta_test):
    payload = {
        "cliente_id": cliente_test["id"],
        "tarjeta_id": tarjeta_test["id"],
        "monto": 500
    }

    response = client.post("/cobros", json=payload)

    assert response.status_code == 200
    data = response.json()

    assert data["status"] == "approved"
    assert data.get("codigo_motivo") is None
    assert "id" in data


def test_historial_cobros_cliente(client, cliente_test, tarjeta_test):
    for monto in (100, 200):
        client.post(
            "/cobros",
            json={
                "cliente_id": cliente_test["id"],
                "tarjeta_id": tarjeta_test["id"],
                "monto": monto
            }
        )

    response = client.get(f"/cobros/{cliente_test['id']}")

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) >= 2

    cobro = data[0]
    assert cobro["cliente_id"] == cliente_test["id"]
    assert cobro["tarjeta_id"] == tarjeta_test["id"]
    assert "status" in cobro


def test_reembolsar_cobro_aprobado(client, cliente_test, tarjeta_test):
    response = client.post(
        "/cobros",
        json={
            "cliente_id": cliente_test["id"],
            "tarjeta_id": tarjeta_test["id"],
            "monto": 300
        }
    )

    cobro_id = response.json()["id"]
    response = client.post(f"/cobros/{cobro_id}/reembolso")

    assert response.status_code == 200
    assert response.json()["msg"] == "Reembolso aplicado correctamente"


def test_reembolsar_cobro_no_aprobado_falla(client, cliente_test, tarjeta_test):
    response = client.post(
        "/cobros",
        json={
            "cliente_id": cliente_test["id"],
            "tarjeta_id": tarjeta_test["id"],
            "monto": 2000
        }
    )

    cobro_id = response.json()["id"]
    response = client.post(f"/cobros/{cobro_id}/reembolso")

    assert response.status_code == 400
    assert "Solo se pueden reembolsar" in response.json()["detail"]
