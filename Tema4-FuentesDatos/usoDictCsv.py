import csv
from pathlib import Path

ruta_csv = Path(__file__).resolve().parent / "recursos" / "empleados.csv"

# Creamos un CSV de prueba con datos de empleados
with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=["nombre", "departamento", "salario"])
    escritor.writeheader()
    escritor.writerows([
        {"nombre": "Ana", "departamento": "IT", "salario": "3000"},
        {"nombre": "Luis", "departamento": "Ventas", "salario": "2500"},
        {"nombre": "Marta", "departamento": "IT", "salario": "3200"},
        {"nombre": "Carlos", "departamento": "RRHH", "salario": "2800"},
        {"nombre": "Elena", "departamento": "Ventas", "salario": "2700"}
    ])

with open(ruta_csv, "r", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    
    # El lector ya sabe los nombres de las columnas
    print("Columnas detectadas:", lector.fieldnames)
    print()
    
    for fila in lector:
        # Accedemos por nombre de columna, no por índice
        print(f"{fila['nombre']} trabaja en {fila['departamento']} y cobra {fila['salario']}€")    