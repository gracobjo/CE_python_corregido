import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]

        print("\nProductos con stock igual a 78 ($eq):")
        for producto in productos.find({"stock": {"$eq": 78}}):
            pprint(producto)

        print("\nProductos con stock distinto de 78 ($ne):")
        for producto in productos.find({"stock": {"$ne": 78}}):
            pprint(producto)

        print("\nProductos con stock menor que 78 ($lt):")
        for producto in productos.find({"stock": {"$lt": 78}}):
            pprint(producto)

        print("\nProductos con stock mayor que 78 ($gt):")
        for producto in productos.find({"stock": {"$gt": 78}}):
            pprint(producto)

        print("\nProductos con stock menor o igual a 78 ($lte):")
        for producto in productos.find({"stock": {"$lte": 78}}):
            pprint(producto)

        print("\nProductos con stock mayor o igual a 78 ($gte):")
        for producto in productos.find({"stock": {"$gte": 78}}):
            pprint(producto)

        print("\nProductos con stock igual a 10, 78 o 100 ($in):")
        for producto in productos.find({"stock": {"$in": [10, 78, 100]}}):
            pprint(producto)

        print("\nProductos con stock distinto de 10, 78 y 100 ($nin):")
        for producto in productos.find({"stock": {"$nin": [10, 78, 100]}}):
            pprint(producto)

        print("\nProductos con categoría distinta de 'Monitores' ($ne):")
        for producto in productos.find({"categoria": {"$ne": "Monitores"}}):
            pprint(producto)

        print("\nProductos con precio mayor que 300 ($gt):")
        for producto in productos.find({"precio": {"$gt": 300}}):
            pprint(producto)

        print("\nProductos de las categorías 'Monitores' o 'Cables' ($in):")
        for producto in productos.find({"categoria": {"$in": ["Monitores", "Cables"]}}):
            pprint(producto)

        print("\nProductos que no son de las categorías 'Monitores', 'Cables' o 'Periféricos' ($nin):")
        for producto in productos.find(
            {"categoria": {"$nin": ["Monitores", "Cables", "Periféricos"]}}
        ):
            pprint(producto)
except PyMongoError as error:
    print(f"No se pudieron consultar los productos: {error}", file=sys.stderr)
    sys.exit(1)
