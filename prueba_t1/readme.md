 API de Clientes, Tarjetas y Cobros 

## Ejecución local del proyecto

Este proyecto consiste en una API REST desarrollada con FastAPI y MongoDB, que permite la gestión de clientes, tarjetas y cobros, incluyendo reembolsos.

Se recomienda ejecutar el proyecto utilizando Docker, aunque también es posible hacerlo mediante virtualenv.

### Opción 1: Ejecutar con Docker (recomendado)

Requisitos

* Docker

* Docker Compose


# Levantar la API

Desde la raíz del proyecto, ejecutar:

* docker compose up api


La API quedará disponible en:

* http://localhost:8000

Documentación interactiva

* Swagger UI: http://localhost:8000/docs

* ReDoc: http://localhost:8000/redoc


# Ejecutar las pruebas unitarias

Para ejecutar las pruebas unitarias del proyecto:

* docker compose run --rm test


Las pruebas se ejecutan utilizando una base de datos en memoria (mongomock), por lo que no afectan la base de datos real.


### Opción 2: Ejecutar con virtualenv (alternativa)

Requisitos

* Python 3.10 o superior

* MongoDB local o ejecutándose en Docker


# Crear entorno virtual
python3 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements-dev.txt

# Configurar variables de entorno
export MONGO_URL=mongodb://localhost:27017

# Ejecutar la API
uvicorn app.main:app --reload


La API quedará disponible en:

* http://127.0.0.1:8000

Ejecutar las pruebas unitarias
* pytest -v


# Notas importantes

Las pruebas unitarias utilizan mongomock, por lo que no requieren una base de datos MongoDB real.

La ejecución normal de la API sí utiliza MongoDB real.

Se recomienda el uso de Docker para evitar problemas de configuración y dependencias.



# Ejemplos de Requests

# Crear cliente

Request

curl -X POST http://127.0.0.1:8000/clientes \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Alejandro Quiroz",
    "email": "alex@test.com",
    "telefono": "1212122121"
  }'


# Response

{
  "id": "694b50cb95b73230d5ea08ae"
}


# Consultar cliente por ID

Request

curl -X GET http://127.0.0.1:8000/clientes/694b50cb95b73230d5ea08ae


# Response

{
  "id": "694b50cb95b73230d5ea08ae",
  "nombre": "Alejandro Quiroz",
  "email": "alex@test.com",
  "telefono": "1212122121",
  "created_at": "2025-12-24T02:32:43.558000",
  "updated_at": "2025-12-24T02:32:43.558000"
}



# Actualizar cliente

Request

curl -X PUT http://127.0.0.1:8000/clientes/6949d0ab9850053893c443a7 \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Alejandro Quiroz JuareZz",
    "telefono": "5512322321"
  }'


# Response

{
  "msg": "Cliente actualizado"
}



# Eliminar cliente

Request

curl -X DELETE http://127.0.0.1:8000/clientes/694b50cb95b73230d5ea08ae


# Response

{
  "msg": "Cliente eliminado"
}



# Tarjetas
# Crear tarjeta
curl -X POST http://127.0.0.1:8000/tarjetas \
  -H "Content-Type: application/json" \
  -d '{
    "cliente_id": "694b51fb95b73230d5ea08af",
    "pan": "4539578763621486"
  }'

{
  "id": "694b520295b73230d5ea08b0"
}


# Consultar tarjeta por ID
curl -X GET http://127.0.0.1:8000/tarjetas/694b520295b73230d5ea08b0

{
  "id": "694b520295b73230d5ea08b0",
  "cliente_id": "694b51fb95b73230d5ea08af",
  "bin": "453957",
  "last4": "1486",
  "pan_masked": "************1486",
  "alias": null,
  "marca": null,
  "created_at": "2025-12-24T02:37:54.973000",
  "updated_at": "2025-12-24T02:37:54.973000"
}

# Actualizar tarjeta
curl -X PUT http://127.0.0.1:8000/tarjetas/694b520295b73230d5ea08b0 \
  -H "Content-Type: application/json" \
  -d '{
    "alias": "Tarjeta principal",
    "marca": "VISA TEST"
  }'

{
  "msg": "Tarjeta actualizada"
}

# Eliminar tarjeta
curl -X DELETE http://127.0.0.1:8000/tarjetas/694b520295b73230d5ea08b0

{
  "msg": "Tarjeta eliminada"
}




# Cobros
# Realizar cobro
curl -X POST http://127.0.0.1:8000/cobros \
  -H "Content-Type: application/json" \
  -d '{
    "cliente_id": "694b51fb95b73230d5ea08af",
    "tarjeta_id": "694b529795b73230d5ea08b1",
    "monto": 555,
    "codigo_motivo": "1"
  }'

{
  "id": "694b52a595b73230d5ea08b2",
  "status": "approved"
}


# Historial de cobros por cliente
curl -X GET http://127.0.0.1:8000/cobros/694b51fb95b73230d5ea08af

[
  {
    "id": "694b52a595b73230d5ea08b2",
    "cliente_id": "694b51fb95b73230d5ea08af",
    "tarjeta_id": "694b529795b73230d5ea08b1",
    "monto": 555.0,
    "fecha_intento": "2025-12-24T02:40:37.252000",
    "status": "approved",
    "codigo_motivo": "1",
    "reembolsado": false,
    "fecha_reembolso": null
  }
]


# Reembolsar cobro
curl -X POST http://127.0.0.1:8000/cobros/694b52a595b73230d5ea08b2/reembolso

{
  "msg": "Reembolso aplicado correctamente"
}




###  Documentación de tarjetas de prueba

Este proyecto utiliza tarjetas de prueba simuladas, con fines exclusivamente académicos y de desarrollo.
No se emplean tarjetas reales ni información financiera sensible.

### Reglas de validación aplicadas a los cobros

Si el monto del cobro es mayor a 1000, el cobro se rechaza con el código MONTO_EXCEDIDO.

Si el último dígito del last4 es impar, el cobro se rechaza con el código LAST4_IMPAR.

En cualquier otro caso, el cobro es aprobado.


# Tarjetas de prueba (last4)
last4	Resultado esperado	Código
1486	Approved	—
1111	Declined	LAST4_IMPAR
9999	Declined	LAST4_IMPAR
Uso de PAN completo (solo para pruebas internas)

Para pruebas internas en entornos locales, se pueden utilizar PANs ficticios que cumplan con el algoritmo de Luhn, por ejemplo:

4111 1111 1111 1111
4539 5787 6362 1486

# Historial de cobros JSON

[
    {
        "id": "694b52a595b73230d5ea08b2",
        "cliente_id": "694b51fb95b73230d5ea08af",
        "tarjeta_id": "694b529795b73230d5ea08b1",
        "monto": 555.0,
        "fecha_intento": "2025-12-24T02:40:37.252000",
        "status": "approved",
        "codigo_motivo": "1",
        "reembolsado": true,
        "fecha_reembolso": "2025-12-24T02:42:04.855000"
    },
    {
        "id": "694b542495b73230d5ea08b3",
        "cliente_id": "694b51fb95b73230d5ea08af",
        "tarjeta_id": "694b529795b73230d5ea08b1",
        "monto": 700.0,
        "fecha_intento": "2025-12-24T02:47:00.311000",
        "status": "approved",
        "codigo_motivo": "1",
        "reembolsado": false,
        "fecha_reembolso": null
    }
]

