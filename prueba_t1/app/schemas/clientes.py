from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ClienteCreate(BaseModel):
    nombre: str = Field(..., example="Juan Pérez")
    email: str = Field(..., example="juan@example.com")
    telefono: str = Field(..., example="+5215512345678")

from datetime import datetime

class ClienteResponse(BaseModel):
    id: str
    nombre: str
    email: str
    telefono: str
    created_at: datetime
    updated_at: datetime

    class Config:
        json_schema_extra = {
            "example": {
                "id": "6949b45a5b03eee584536e61",
                "nombre": "Juan Pérez",
                "email": "juan@example.com",
                "telefono": "+5215512345678",
                "created_at": "2025-12-22T15:30:00Z",
                "updated_at": "2025-12-22T15:45:00Z"
            }
        }


class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    email: Optional[str] = None
    telefono: Optional[str] = None

    class Config:
        json_schema_extra = {
            "example": {
                "nombre": "Juan P.",
                "email": "juanp@example.com"
            }
        }

class ClienteActualizadoResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {"example": {"msg": "Cliente actualizado"}}

class ClienteEliminadoResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {"example": {"msg": "Cliente eliminado"}}

class ClienteCreateResponse(BaseModel):
    id: str

    class Config:
        json_schema_extra = {"example": {"id": "6949b45a5b03eee584536e61"}}
