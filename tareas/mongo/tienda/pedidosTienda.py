import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        tienda = cliente["tienda"]
        pedidos = tienda["pedidos"]
        print("Documentos de la colección pedidos:")
        for pedido in pedidos.find():
            pprint(pedido)
except PyMongoError as error:
    print(f"No se pudieron consultar los pedidos: {error}", file=sys.stderr)
    sys.exit(1)
