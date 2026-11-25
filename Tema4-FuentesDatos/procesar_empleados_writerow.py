import csv
from pathlib import Path

ruta_csv = Path(__file__).resolve().parent / "recursos" / "empleados_procesados.csv"
# 1. Datos de origen (lista de diccionarios)
empleados = [
    {"nombre": "Ana", "edad": 30, "departamento": "IT"},
    {"nombre": "Luis", "edad": 25, "departamento": "Ventas"},
    {"nombre": "Marta", "edad": 35, "departamento": "IT"},
    {"nombre": "Carlos", "edad": 22, "departamento": "RRHH"}
]

# 2. Abrimos el fichero en modo escritura
with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
    
    # Creamos el objeto writer
    escritor = csv.writer(archivo)
    
    # 3. Escribimos la cabecera (UNA sola fila)
    escritor.writerow(["Nombre", "Edad", "Departamento", "Es Senior"])
    
    # 4. Recorremos los datos y escribimos FILA A FILA
    for emp in empleados:
        
        # Lógica de negocio: calculamos un nuevo valor al vuelo
        es_senior = "Sí" if emp["edad"] >= 30 else "No"
        
        # Preparamos la fila como una lista (el orden debe coincidir con la cabecera)
        fila_a_escribir = [
            emp["nombre"], 
            emp["edad"], 
            emp["departamento"], 
            es_senior
        ]
        
        # 5. Escribimos esa única fila en el disco
        escritor.writerow(fila_a_escribir)

print("✅ Fichero 'empleados_procesados.csv' generado correctamente.")