from fastapi import APIRouter, HTTPException
from bson import ObjectId
from datetime import datetime
from app.database import cobros, tarjetas
from app.schemas.cobros import (
    CobroCreate,
    CobroCreateResponse,
    CobroItem,
    CobroReembolsoResponse
)

router = APIRouter()


@router.post(
    "/cobros",
    response_model=CobroCreateResponse,
    summary="Crear cobro",
    description="Crea un cobro usando tarjeta de un cliente y devuelve el estado (approved/declined)."
)
def crear_cobro(data: CobroCreate):
    tarjeta = tarjetas.find_one({"_id": ObjectId(data.tarjeta_id)})

    if not tarjeta:
        raise HTTPException(status_code=404, detail="Tarjeta no encontrada")

    monto = data.monto
    last4 = tarjeta["last4"]

    codigo_motivo = getattr(data, "codigo_motivo", None)
    status = "approved"

    if not codigo_motivo:
        if monto > 1000:
            status = "declined"
            codigo_motivo = "MONTO_EXCEDIDO"
        elif int(last4[-1]) % 2 != 0:
            status = "declined"
            codigo_motivo = "LAST4_IMPAR"

    cobro = {
        "cliente_id": data.cliente_id,
        "tarjeta_id": data.tarjeta_id,
        "monto": monto,
        "fecha_intento": datetime.utcnow(),
        "status": status,
        "codigo_motivo": codigo_motivo,
        "reembolsado": False,
        "fecha_reembolso": None
    }

    result = cobros.insert_one(cobro)

    return {
        "id": str(result.inserted_id),
        "status": status,
        "codigo_motivo": codigo_motivo
    }


@router.get(
    "/cobros/{cliente_id}",
    response_model=list[CobroItem],
    summary="Historial de cobros",
    description="Devuelve todos los cobros de un cliente."
)
def historial_cobros(cliente_id: str):
    resultado = []
    for cobro in cobros.find({"cliente_id": cliente_id}):
        cobro["_id"] = str(cobro["_id"])
        resultado.append({
            "id": cobro["_id"],
            "cliente_id": cobro["cliente_id"],
            "tarjeta_id": cobro["tarjeta_id"],
            "monto": cobro["monto"],
            "fecha_intento": cobro["fecha_intento"],
            "status": cobro["status"],
            "codigo_motivo": cobro["codigo_motivo"],
            "reembolsado": cobro["reembolsado"],
            "fecha_reembolso": cobro["fecha_reembolso"]
        })
    return resultado


@router.post(
    "/cobros/{id}/reembolso",
    response_model=CobroReembolsoResponse,
    summary="Reembolsar cobro",
    description="Permite reembolsar un cobro aprobado y no reembolsado."
)
def reembolsar_cobro(id: str):
    cobro = cobros.find_one({"_id": ObjectId(id)})

    if not cobro:
        raise HTTPException(status_code=404, detail="Cobro no encontrado")

    if cobro["status"] != "approved":
        raise HTTPException(status_code=400, detail="Solo se pueden reembolsar cobros aprobados")

    if cobro["reembolsado"]:
        raise HTTPException(status_code=400, detail="El cobro ya fue reembolsado")

    cobros.update_one(
        {"_id": ObjectId(id)},
        {"$set": {"reembolsado": True, "fecha_reembolso": datetime.utcnow()}}
    )

    return {"msg": "Reembolso aplicado correctamente"}
