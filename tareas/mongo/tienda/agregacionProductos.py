import sys
from pprint import pprint

from pymongo import MongoClient
from pymongo.errors import PyMongoError


pipeline = [
    {"$match": {"categoria": "Periféricos"}}, #Etapa de filtrado por categoría
    {"$sort": {"precio": -1}}, #Etapa de ordenamiento por precio descendente
    {"$project": {"_id": 0, "nombre": 1, "precio": 1}},#Etapa de proyección para mostrar solo nombre y precio
]

pipeline_precio_medio = [
    {"$group": {"_id": "$categoria", "precio_medio": {"$avg": "$precio"}}},#Etapa de agrupamiento por categoría y cálculo del precio medio
    {"$addFields": {"precio_medio_con_iva": {"$multiply": ["$precio_medio", 1.21]}}},#Etapa de adición del campo precio medio con IVA
    {"$project": {
        "precio_medio": {"$round": ["$precio_medio", 2]},#Etapa de proyección para redondear el precio medio a 2 decimales
        "precio_medio_con_iva": {"$round": ["$precio_medio_con_iva", 2]},#Etapa de proyección para redondear el precio medio con IVA a 2 decimales
    }},
    #{"$limit": 5}, #Etapa de limitación para mostrar solo hasta cinco categorías
]

actualizacion_iva = [
    {"$set": {"precio_con_iva": {"$round": [{"$multiply": ["$precio", 1.21]}, 2]}}},
]

try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"]
        print("\nPeriféricos ordenados por precio descendente:")
        for resultado in productos.aggregate(pipeline):
            pprint(resultado)

        print("\nPrecio medio por categoría, con y sin IVA:")
        for resultado in productos.aggregate(pipeline_precio_medio):
            pprint(resultado)

        resultado = productos.update_many(
            {"$expr": {"$isNumber": "$precio"}},
            actualizacion_iva,
        )
        print(
            f"\nIVA calculado para {resultado.matched_count} productos "
            f"({resultado.modified_count} modificados)."
        )
except PyMongoError as error:
    print(f"No se pudo realizar la agregación: {error}", file=sys.stderr)
    sys.exit(1)
