from fastapi import FastAPI
from app.routes import clientes, tarjetas, cobros

app = FastAPI()

app.include_router(clientes.router)
app.include_router(tarjetas.router)
app.include_router(cobros.router)
