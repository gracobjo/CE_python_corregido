import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        tienda = cliente["tienda"]
        usuarios = tienda["usuarios"]
        print("Documentos de la colección usuarios:")
        for usuario in usuarios.find():
            pprint(usuario)
except PyMongoError as error:
    print(f"No se pudieron consultar los usuarios: {error}", file=sys.stderr)
    sys.exit(1)
