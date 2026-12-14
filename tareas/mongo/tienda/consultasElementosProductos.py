import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]

        print("\nProductos que tienen el campo stock ($exists: true):")
        for producto in productos.find({"stock": {"$exists": True}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos que no tienen el campo stock ($exists: false):")
        for producto in productos.find({"stock": {"$exists": False}}):
            pprint(producto)

        print ("="*150)    

        print("\nProductos cuyo nombre coincide con el tipo cadena ($type: string):")
        for producto in productos.find({"nombre": {"$type": "string"}}):
            pprint(producto)

        print ("="*150)     

        print("\nProductos cuyo precio coincide con un tipo numérico ($type: number):")
        for producto in productos.find({"precio": {"$type": "number"}}):
            pprint(producto)

        print("=" * 150)

        print("\nProductos cuyo stock coincide con el tipo nulo ($type: null):")
        for producto in productos.find({"stock": {"$type": "null"}}):
            pprint(producto)

        print("=" * 150)
except PyMongoError as error:
    print(f"No se pudieron consultar los productos: {error}", file=sys.stderr)
    sys.exit(1)
