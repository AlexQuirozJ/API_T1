from pydantic import BaseModel

class ClienteActualizadoResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {
            "example": {
                "msg": "Cliente actualizado"
            }
        }


class ClienteEliminadoResponse(BaseModel):
    msg: str

    class Config:
        json_schema_extra = {
            "example": {
                "msg": "Cliente eliminado"
            }
        }
