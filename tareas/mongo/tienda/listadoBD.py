import sys

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        bases_de_datos = cliente.list_database_names()
        print("Conexión a MongoDB establecida correctamente.")
        print("Bases de datos disponibles:")
        for nombre in bases_de_datos:
            print(f" - {nombre}")
except PyMongoError as error:
    print(f"No se pudo consultar MongoDB: {error}", file=sys.stderr)
    sys.exit(1)