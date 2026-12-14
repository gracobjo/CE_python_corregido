import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]

        print("\nProductos cuyo precio es superior al stock ($expr):")
        for producto in productos.find({"$expr": {"$gt": ["$precio", "$stock"]}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuyo nombre comienza por 'monitor' ($regex):")
        for producto in productos.find({"nombre": {"$regex": "^monitor", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuyo nombre contiene 'gaming' ($regex):")
        for producto in productos.find({"nombre": {"$regex": "gaming", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuyo nombre termina con 'USB' ($regex):")
        for producto in productos.find({"nombre": {"$regex": "USB$", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuya categoría empieza por 'P' y termina en 's' ($regex):")
        for producto in productos.find({"categoria": {"$regex": "^P.*s$"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuya categoría contiene A, B o C ([ABC], sin distinguir mayúsculas):")
        for producto in productos.find({"categoria": {"$regex": "[ABC]", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuya categoría empieza por A, B o C (^[ABC], sin distinguir mayúsculas):")
        for producto in productos.find({"categoria": {"$regex": "^[ABC]", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuya categoría termina en A, B o C ([A-C]$, sin distinguir mayúsculas):")
        for producto in productos.find({"categoria": {"$regex": "[A-C]$", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuya categoría no contiene A, B ni C (^[^ABC]*$, sin distinguir mayúsculas):")
        for producto in productos.find({"categoria": {"$regex": "^[^ABC]*$", "$options": "i"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuyo nombre contiene un dígito ([0-9]):")
        for producto in productos.find({"nombre": {"$regex": "[0-9]"}}):
            pprint(producto)

        print("=" * 150)

except PyMongoError as error:
    print(f"No se pudieron consultar los productos: {error}", file=sys.stderr)
    sys.exit(1)
