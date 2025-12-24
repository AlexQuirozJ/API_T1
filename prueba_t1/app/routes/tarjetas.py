from fastapi import APIRouter, HTTPException
from bson import ObjectId
from datetime import datetime
from app.database import tarjetas
from app.luhn import validar_luhn
from app.schemas.tarjetas import (
    TarjetaCreate,
    TarjetaCreateResponse,
    TarjetaResponse,
    TarjetaUpdateResponse,
    TarjetaDeleteResponse, TarjetaUpdate
)

router = APIRouter()


def validar_object_id(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(400, "ID inválido")


@router.post(
    "/tarjetas",
    response_model=TarjetaCreateResponse,
    summary="Crear tarjeta",
    description="Crea una tarjeta para un cliente. Valida que el PAN cumpla Luhn."
)
def crear_tarjeta(data: TarjetaCreate):
    pan = data.pan

    if not validar_luhn(pan):
        raise HTTPException(400, "Tarjeta inválida")

    tarjeta = {
        "cliente_id": ObjectId(data.cliente_id),
        "bin": pan[:6],
        "last4": pan[-4:],
        "pan_masked": "************" + pan[-4:],
        "created_at": datetime.utcnow(),
        "updated_at": datetime.utcnow()
    }

    result = tarjetas.insert_one(tarjeta)
    return {"id": str(result.inserted_id)}


@router.get(
    "/tarjetas/{id}",
    response_model=TarjetaResponse
)
def obtener_tarjeta(id: str):
    validar_object_id(id)
    tarjeta = tarjetas.find_one({"_id": ObjectId(id)})
    if not tarjeta:
        raise HTTPException(404, "Tarjeta no encontrada")

    return {
        "id": str(tarjeta["_id"]),
        "cliente_id": str(tarjeta["cliente_id"]),
        "bin": tarjeta["bin"],
        "last4": tarjeta["last4"],
        "pan_masked": tarjeta["pan_masked"],
        "alias": tarjeta.get("alias"),  
        "marca": tarjeta.get("marca"),  
        "created_at": tarjeta["created_at"],
        "updated_at": tarjeta["updated_at"]
    }



@router.put(
    "/tarjetas/{id}",
    response_model=TarjetaUpdateResponse,
    summary="Actualizar tarjeta",
    description="Solo se pueden actualizar metadatos (alias, marca), no datos sensibles de la tarjeta."
)
def actualizar_tarjeta(id: str, data: TarjetaUpdate):
    validar_object_id(id)

    campos_prohibidos = {"pan", "last4", "bin", "pan_masked"}
    update_data = data.dict(exclude_unset=True)

    for campo in campos_prohibidos:
        if campo in update_data:
            raise HTTPException(
                status_code=400,
                detail="No se permite actualizar datos sensibles de la tarjeta"
            )

    if not update_data:
        raise HTTPException(status_code=400, detail="No hay datos para actualizar")

    update_data["updated_at"] = datetime.utcnow()

    result = tarjetas.update_one(
        {"_id": ObjectId(id)},
        {"$set": update_data}
    )

    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Tarjeta no encontrada")

    return {"msg": "Tarjeta actualizada"}


@router.delete(
    "/tarjetas/{id}",
    response_model=TarjetaDeleteResponse,
    summary="Eliminar tarjeta",
    description="Elimina una tarjeta por su ID."
)
def eliminar_tarjeta(id: str):
    validar_object_id(id)

    result = tarjetas.delete_one({"_id": ObjectId(id)})

    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Tarjeta no encontrada")

    return {"msg": "Tarjeta eliminada"}
