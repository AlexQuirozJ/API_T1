from fastapi import APIRouter, HTTPException
from bson import ObjectId
from datetime import datetime
from app.database import clientes
from app.schemas.clientes import ClienteCreate, ClienteUpdate, ClienteResponse
from app.schemas.clientes import (
    ClienteActualizadoResponse,
    ClienteEliminadoResponse,
    ClienteCreateResponse
)


router = APIRouter()

def validar_object_id(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(400, "ID inválido")

@router.post(
    "/clientes",
    response_model=ClienteCreateResponse,
    summary="Crear cliente",
    description="Crea un nuevo cliente con nombre, email y teléfono."
)
def crear_cliente(data: ClienteCreate):
    cliente = {
        "nombre": data.nombre,
        "email": data.email,
        "telefono": data.telefono,
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }
    result = clientes.insert_one(cliente)
    return {"id": str(result.inserted_id)}


@router.get("/clientes/{id}", response_model=ClienteResponse)
def obtener_cliente(id: str):
    validar_object_id(id)
    cliente = clientes.find_one({"_id": ObjectId(id)})
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")

    return {
        "id": str(cliente["_id"]),
        "nombre": cliente["nombre"],
        "email": cliente["email"],
        "telefono": cliente["telefono"],
        "created_at": cliente["created_at"],
        "updated_at": cliente["updated_at"]
    }

def obtener_cliente(id: str):
    validar_object_id(id)
    cliente = clientes.find_one({"_id": ObjectId(id)})
    if not cliente:
        raise HTTPException(404, "Cliente no encontrado")
    return {
        "id": str(cliente["_id"]),
        "nombre": cliente["nombre"],
        "email": cliente["email"],
        "telefono": cliente["telefono"]
    }


@router.put(
    "/clientes/{id}",
    response_model=ClienteActualizadoResponse,
    summary="Actualizar cliente",
    description="Actualiza los campos permitidos de un cliente."
)
def actualizar_cliente(id: str, data: ClienteUpdate):
    validar_object_id(id)
    update_data = {k: v for k, v in data.dict(exclude_unset=True).items()}
    update_data["updated_at"] = datetime.utcnow()

    result = clientes.update_one({"_id": ObjectId(id)}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(404, "Cliente no encontrado")
    return {"msg": "Cliente actualizado"}


@router.delete(
    "/clientes/{id}",
    response_model=ClienteEliminadoResponse,
    summary="Eliminar cliente",
    description="Elimina un cliente por su ID."
)
def eliminar_cliente(id: str):
    validar_object_id(id)
    result = clientes.delete_one({"_id": ObjectId(id)})
    if result.deleted_count == 0:
        raise HTTPException(404, "Cliente no encontrado")
    return {"msg": "Cliente eliminado"}
