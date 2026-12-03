import sys
from datetime import datetime
from pprint import pprint

from pymongo import ASCENDING, MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        usuarios = cliente["tienda"]["usuarios"]

        print("\nUsuarios cuyo nombre contiene 'a' (sin distinguir mayúsculas):")
        for usuario in usuarios.find({"nombre": {"$regex": "a", "$options": "i"}}):
            pprint(usuario)

        print("\nUsuarios ordenados por nombre ascendente:")
        for usuario in usuarios.find().sort("nombre", ASCENDING):
            pprint(usuario)

        print("\nUsuarios registrados desde el 1 de enero de 2024:")
        for usuario in usuarios.find({"fecha_registro": {"$gte": datetime(2024, 1, 1)}}):
            pprint(usuario)
except PyMongoError as error:
    print(f"No se pudieron consultar los usuarios: {error}", file=sys.stderr)
    sys.exit(1)
