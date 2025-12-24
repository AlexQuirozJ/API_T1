from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class CobroCreate(BaseModel):
    cliente_id: str = Field(..., example="6949b45a5b03eee584536e61")
    tarjeta_id: str = Field(..., example="6949b45a5b03eee584536e62")
    monto: float = Field(..., example=500.50)
    codigo_motivo: Optional[str] = Field(None, example="TEST_MOTIVO") 


class CobroCreateResponse(BaseModel):
    id: str
    status: str

    class Config:
        json_schema_extra = {
            "example": {
                "id": "6949b45a5b03eee584536e63",
                "status": "approved"
            }
        }


class CobroItem(BaseModel):
    id: str
    cliente_id: str
    tarjeta_id: str
    monto: float
    fecha_intento: datetime
    status: str
    codigo_motivo: Optional[str]
    reembolsado: bool
    fecha_reembolso: Optional[datetime]

    class Config:
        json_schema_extra = {
            "example": {
                "id": "6949b45a5b03eee584536e63",
                "cliente_id": "6949b45a5b03eee584536e61",
                "tarjeta_id": "6949b45a5b03eee584536e62",
                "monto": 500.5,
                "fecha_intento": "2025-12-22T15:30:00Z",
                "status": "approved",
                "codigo_motivo": None,
                "reembolsado": False,
                "fecha_reembolso": None
            }
        }


class CobroReembolsoResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {
            "example": {"msg": "Reembolso aplicado correctamente"}
        }
