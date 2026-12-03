import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        tienda = cliente["tienda"]
        for nombre in tienda.list_collection_names():
            print(f"\nColección: {nombre}")
            coleccion = tienda[nombre]
            for documento in coleccion.find():
                pprint(documento)
except PyMongoError as error:
    print(f"No se pudieron consultar las colecciones de tienda: {error}", file=sys.stderr)
    sys.exit(1)
