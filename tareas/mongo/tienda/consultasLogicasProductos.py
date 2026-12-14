import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]

        print("\nMonitores con precio superior a 300 ($and):")
        for producto in productos.find(
            {"$and": [{"categoria": "Monitores"}, {"precio": {"$gt": 300}}]}
        ):
            pprint(producto)

        print("\nProductos de la categoría 'Cables' o con stock menor que 10 ($or):")
        for producto in productos.find(
            {"$or": [{"categoria": "Cables"}, {"stock": {"$lt": 10}}]}
        ):
            pprint(producto)

        print("\nProductos cuyo precio no cumple ser mayor que 100 ($not):")
        for producto in productos.find({"precio": {"$not": {"$gt": 100}}}):
            pprint(producto)

        print("\nProductos que no son auriculares ni tienen stock menor que 40 ($nor):")
        for producto in productos.find(
            {"$nor": [{"categoria": "Auriculares"}, {"stock": {"$lt": 40}}]}
        ):
            pprint(producto)

        print("\nMonitores o cables con stock mayor que 0 ($and y $or):")
        for producto in productos.find(
            {
                "$and": [
                    {"$or": [{"categoria": "Monitores"}, {"categoria": "Cables"}]},
                    {"stock": {"$gt": 0}},
                ]
            }
        ):
            pprint(producto)
except PyMongoError as error:
    print(f"No se pudieron consultar los productos: {error}", file=sys.stderr)
    sys.exit(1)
