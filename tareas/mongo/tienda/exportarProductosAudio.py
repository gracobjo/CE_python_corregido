import argparse
import csv
import math
import re
import sys

from pymongo import MongoClient
from pymongo.errors import PyMongoError


filtros_stock = {
    "30": {"$eq": 30},
    "40-50": {"$gte": 40, "$lte": 50},
    "0-70": {"$gte": 0, "$lte": 70},
    "70": {"$eq": 70},
    "mas-70": {"$gt": 70},
}


def filtro_precio(valor):
    partes = valor.split("-")
    if len(partes) > 2 or not any(partes):
        raise argparse.ArgumentTypeError("usa PRECIO, MIN-MAX, MIN- o -MAX")

    def numero(texto):
        if not re.fullmatch(r"[0-9]+(?:\.[0-9]+)?", texto):
            raise argparse.ArgumentTypeError("los precios deben ser números no negativos")
        resultado = float(texto) if "." in texto else int(texto)
        if isinstance(resultado, float) and not math.isfinite(resultado):
            raise argparse.ArgumentTypeError("el precio es demasiado grande")
        if isinstance(resultado, int) and resultado > 2**63 - 1:
            raise argparse.ArgumentTypeError("el precio es demasiado grande")
        return resultado

    if len(partes) == 1:
        return {"$eq": numero(partes[0])}

    minimo = numero(partes[0]) if partes[0] else None
    maximo = numero(partes[1]) if partes[1] else None
    if minimo is not None and maximo is not None and minimo > maximo:
        raise argparse.ArgumentTypeError("el precio mínimo no puede superar al máximo")
    condicion = {}
    if minimo is not None:
        condicion["$gte"] = minimo
    if maximo is not None:
        condicion["$lte"] = maximo
    return condicion


parser = argparse.ArgumentParser(description="Exportar productos de una categoría a CSV")
parser.add_argument("--categoria", default="Audio", help="Categoría exacta (por defecto: Audio)")
parser.add_argument("--stock", choices=[*filtros_stock, "todos"], default="todos")
parser.add_argument(
    "--precio",
    type=filtro_precio,
    help="Precio exacto o rango inclusivo: PRECIO, MIN-MAX, MIN- o -MAX",
)
parser.add_argument("--salida", help="Ruta del archivo CSV")
argumentos = parser.parse_args()

if not argumentos.categoria.strip():
    parser.error("la categoría no puede estar vacía")

salida = argumentos.salida
if salida is None:
    salida = "productos_audio.csv" if argumentos.categoria.lower() == "audio" else "productos.csv"

filtro = {
    "nombre": {"$regex": r"[\s\S]"},
    "categoria": {"$regex": rf"^{re.escape(argumentos.categoria)}\z", "$options": "i"},
}
if argumentos.precio is not None:
    filtro["precio"] = argumentos.precio
if argumentos.stock == "todos":
    filtro["$or"] = [{"stock": condicion} for condicion in filtros_stock.values()]
else:
    filtro["stock"] = filtros_stock[argumentos.stock]

columnas = ["nombre", "precio", "stock", "categoria"]
proyeccion = {"_id": 0, **{columna: 1 for columna in columnas}}

try:
    with MongoClient("mongodb://localhost:27017", serverSelectionTimeoutMS=5000) as cliente:
        productos = cliente["tienda"]["productos"].find(filtro, proyeccion)
        with open(salida, "w", newline="", encoding="utf-8") as archivo:
            escritor = csv.DictWriter(archivo, fieldnames=columnas)
            escritor.writeheader()
            escritor.writerows(productos)
    print(f"Productos exportados a {salida}")
except (PyMongoError, OSError) as error:
    print(f"No se pudieron exportar los productos: {error}", file=sys.stderr)
    sys.exit(1)
