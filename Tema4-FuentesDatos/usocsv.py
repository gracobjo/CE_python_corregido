import csv
from pathlib import Path

ruta_csv = Path(__file__).resolve().parent / "recursos" / "datos-ejemplo.csv"

# Datos que queremos guardar (lista de diccionarios)
datos = [
    {"nombre": "Ana", "edad": "30", "ciudad": "Madrid"},
    {"nombre": "Luis", "edad": "25", "ciudad": "Barcelona"},
    {"nombre": "Marta", "edad": "35", "ciudad": "Valencia"}
]

# Nombres de las columnas (cabecera)
cabecera = ["nombre", "edad", "ciudad"]

# Escribir en el CSV
with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
    # Creamos el escritor, indicándole los nombres de las columnas
    escritor = csv.DictWriter(archivo, fieldnames=cabecera)
    
    escritor.writeheader()  # Escribe la primera fila: nombre,edad,ciudad
    escritor.writerows(datos)  # Escribe todas las filas de golpe

print("✅ Fichero CSV creado correctamente.")