import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]

        print("\nProductos cuyo nombre comienza por 'monitor':")
        for producto in productos.find({"nombre": {"$regex": "^monitor", "$options": "i"}}):
            pprint(producto)

        print("\nProductos cuyo nombre contiene 'gaming':")
        for producto in productos.find({"nombre": {"$regex": "gaming", "$options": "i"}}):
            pprint(producto)

        print("\nProductos cuyo nombre contiene 'DDR':")
        for producto in productos.find({"nombre": {"$regex": "DDR", "$options": "i"}}):
            pprint(producto)    

        print("\nProductos cuyo nombre termina en '4k':")
        for producto in productos.find({"nombre": {"$regex": "4k$", "$options": "i"}}):
            pprint(producto)

        print("\nProductos cuyo nombre empieza por 'D' y termina en 'B':")
        for producto in productos.find({"nombre": {"$regex": "^D.*B$", "$options": "i"}}):
            pprint(producto)
except PyMongoError as error:
    print(f"No se pudieron consultar los productos: {error}", file=sys.stderr)
    sys.exit(1)
