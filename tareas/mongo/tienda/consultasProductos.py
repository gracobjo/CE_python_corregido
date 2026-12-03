import sys
from pprint import pprint

from pymongo import ASCENDING, MongoClient
from pymongo.errors import PyMongoError


try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]

        print("\nProductos con precio mayor o igual a 50:")
        for producto in productos.find({"precio": {"$gte": 50}}):
            pprint(producto)

        print("\nProductos con precio mayor que 100:")
        for producto in productos.find({"precio": {"$gt": 100}}):
            pprint(producto)

        precio_minimo = 15
        precio_maximo = 50
        print(f"\nProductos con precio entre {precio_minimo} y {precio_maximo}, incluidos:")
        for producto in productos.find({"precio": {"$gte": precio_minimo, "$lte": precio_maximo}}):
            pprint(producto)

        precio_exacto = 15
        print(f"\nProductos con precio igual a {precio_exacto}:")
        for producto in productos.find({"precio": precio_exacto}):
            pprint(producto)

        print("\nProductos ordenados por precio ascendente:")
        for producto in productos.find().sort("precio", ASCENDING):
            pprint(producto)

        print("\nProductos cuyo nombre contiene 'a' (sin distinguir mayúsculas):")
        for producto in productos.find({"nombre": {"$regex": "a", "$options": "i"}}):
            pprint(producto)

        categoria = "Monitores"
        print(f"\nProductos de la categoría '{categoria}':")
        for producto in productos.find({"categoria": categoria}):
            pprint(producto)

        print("\nProductos de la categoría 'Periféricos' o con precio igual a 299:")
        for producto in productos.find(
            {"$or": [{"categoria": "Periféricos"}, {"precio": 299}]}
        ):
            pprint(producto)

        nombre_producto = "Monitor 27 pulgadas 4K"

        print(f"\nProductos con el nombre exacto '{nombre_producto}':")
        for producto in productos.find({"nombre": nombre_producto}):
            pprint(producto)

        print(f"\nPrimer producto con el nombre exacto '{nombre_producto}':")
        producto = productos.find_one({"nombre": nombre_producto})
        if producto is None:
            print("No se encontró el producto.")
        else:
            pprint(producto)
except PyMongoError as error:
    print(f"No se pudieron consultar los productos: {error}", file=sys.stderr)
    sys.exit(1)
