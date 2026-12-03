import sys

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        tienda = cliente["tienda"]
        colecciones = tienda.list_collection_names()
        print(f"Base de datos seleccionada: {tienda.name}")
        print("Colecciones disponibles:")
        for nombre in colecciones:
            print(f" - {nombre}")
        if not colecciones:
            print(" - No hay colecciones disponibles.")
except PyMongoError as error:
    print(f"No se pudo consultar la base de datos tienda: {error}", file=sys.stderr)
    sys.exit(1)
