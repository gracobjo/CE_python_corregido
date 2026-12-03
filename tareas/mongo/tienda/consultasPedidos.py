import sys
from pprint import pprint

from pymongo import DESCENDING, MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        pedidos = cliente["tienda"]["pedidos"]

        print("\nPedidos con total mayor o igual a 50:")
        for pedido in pedidos.find({"total": {"$gte": 50}}):
            pprint(pedido)

        print("\nPedidos ordenados por fecha, del más reciente al más antiguo:")
        for pedido in pedidos.find().sort("fecha_pedido", DESCENDING):
            pprint(pedido)

        print("\nPedidos en estado 'Procesando':")
        for pedido in pedidos.find({"estado": "Procesando"}):
            pprint(pedido)
except PyMongoError as error:
    print(f"No se pudieron consultar los pedidos: {error}", file=sys.stderr)
    sys.exit(1)
