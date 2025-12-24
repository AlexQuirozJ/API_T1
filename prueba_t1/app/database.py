from pymongo import MongoClient

client = MongoClient("mongodb://mongo:27017")
db = client["prueba_t1"]

clientes = db["clientes"]
tarjetas = db["tarjetas"]
cobros = db["cobros"]
