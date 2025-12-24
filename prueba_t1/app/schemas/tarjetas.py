from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class TarjetaUpdate(BaseModel):
    alias: Optional[str] = None
    marca: Optional[str] = None 

class TarjetaCreate(BaseModel):
    cliente_id: str = Field(..., example="6949b45a5b03eee584536e61")
    pan: str = Field(..., example="4539578763621486")

class TarjetaCreateResponse(BaseModel):
    id: str

    class Config:
        json_schema_extra = {
            "example": {
                "id": "6949b45a5b03eee584536e61"
            }
        }

class TarjetaResponse(BaseModel):
    id: str
    cliente_id: str
    bin: str
    last4: str
    pan_masked: str
    alias: Optional[str] = None
    marca: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        json_schema_extra = {
            "example": {
                "id": "6949ccce3d098e79355242c5",
                "cliente_id": "6949ccc93d098e79355242c4",
                "bin": "453957",
                "last4": "1486",
                "pan_masked": "************1486",
                "alias": "Tarjeta principal",
                "marca": "VISA TEST",
                "created_at": "2025-12-22T22:57:18.860000",
                "updated_at": "2025-12-22T22:57:28.749000"
            }
        }

class TarjetaUpdateResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {
            "example": {
                "msg": "Tarjeta actualizada"
            }
        }

class TarjetaDeleteResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {
            "example": {
                "msg": "Tarjeta eliminada"
            }
        }