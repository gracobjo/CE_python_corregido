import csv
from pathlib import Path

recursos = Path(__file__).resolve().parent / "recursos"

# Datos extraídos (sin cabecera)
datos = [
    ["75393127R", "Cristina Hernández Ruiz", "47", "Vigo", "946920448"],
    ["59725148J", "Elena Martínez Jiménez", "76", "Bilbao", "754101479"],
    ["26659883P", "Isabel Jiménez González", "65", "Valencia", "685493647"],
    ["13419968C", "Alejandro López Jiménez", "79", "Vitoria", "941377996"],
    ["37454791G", "Marta Pérez García", "65", "Alicante", "692541743"],
    ["97885803B", "Laura Sánchez López", "58", "Málaga", "956942130"],
    ["45517540B", "Elena Gómez Muñoz", "31", "Zaragoza", "799952158"],
    ["59766796P", "Marta Gómez García", "53", "Valladolid", "978825842"],
    ["66904642B", "Alejandro Jiménez Jiménez", "51", "Palma", "965091895"],
    ["82599272Q", "Elena Jiménez Álvarez", "24", "Málaga", "724586666"],
    ["91651892C", "Ana Romero González", "73", "Tarrasa", "610588937"],
    ["52934679H", "Sofía Pérez Muñoz", "24", "Sevilla", "720660855"],
    ["70179371T", "Carlos Ruiz Gutiérrez", "50", "Murcia", "933842462"],
    ["33125718Z", "Francisco Alonso Fernández", "38", "Alicante", "783537883"],
    ["17634862A", "Pablo Muñoz Gutiérrez", "76", "Sevilla", "948070615"],
    ["68850119X", "Pablo Rodríguez Martínez", "54", "Zaragoza", "711414564"],
    ["94190694J", "Diego Jiménez Gutiérrez", "58", "Vitoria", "774899027"],
    ["42044024R", "Javier García Gómez", "35", "Palma", "948047393"],
    ["71042738Q", "Carlos Fernández Gutiérrez", "50", "Palma", "936545504"],
    ["16462229W", "Elena Martínez Hernández", "23", "Valladolid", "933331997"],
    ["26069002C", "Jorge Díaz Jiménez", "75", "Vigo", "629313792"],
    ["96472368H", "Pablo Martínez Muñoz", "61", "Zaragoza", "688750923"],
    ["60038945K", "Sofía Jiménez Hernández", "79", "Murcia", "779060888"],
    ["96745298F", "Jorge Gutiérrez Romero", "70", "Sevilla", "666752866"],
    ["87460555L", "Cristina Díaz Alonso", "32", "Tarrasa", "736896629"],
    ["85556136T", "Alejandro Alonso Gómez", "70", "Alicante", "955628477"],
    ["12399872C", "Ana Hernández Alonso", "49", "Elche", "658831195"],
    ["70660049R", "Diego Jiménez Pérez", "40", "Valencia", "942186539"],
    ["13904940R", "Elena Pérez Pérez", "25", "Vigo", "739501538"]
]

# Crear el CSV original
with open(recursos / "personas.csv", "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    # Añadimos cabecera para que sea más legible
    escritor.writerow(["dni", "nombre", "edad", "ciudad", "telefono"])
    escritor.writerows(datos)

print("✅ Fichero personas.csv creado correctamente")

#Paso 2: Leer, ordenar por DNI y guardar en otro CSV
import csv

# 1. Leer el CSV original
with open(recursos / "personas.csv", "r", newline="", encoding="utf-8") as archivo:
    lector = csv.reader(archivo)
    
    cabecera = next(lector)  # Leemos la primera fila (cabecera)
    filas = list(lector)     # Leemos el resto de filas en una lista

# 2. Ordenar por el primer campo (DNI, índice 0)
# sorted() devuelve una nueva lista ordenada
# key=lambda fila: fila[0] indica que ordene por el primer elemento de cada fila
filas_ordenadas = sorted(filas, key=lambda fila: fila[0])

# 3. Escribir el CSV ordenado
with open(recursos / "personas_ordenadas.csv", "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(cabecera)       # Escribimos la cabecera
    escritor.writerows(filas_ordenadas)  # Escribimos las filas ordenadas

print("✅ Fichero personas_ordenadas.csv creado correctamente")

# 4. Mostrar el resultado
print("\n--- Primeras 5 filas del CSV ordenado ---")
with open(recursos / "personas_ordenadas.csv", "r", newline="", encoding="utf-8") as archivo:
    lector = csv.reader(archivo)
    for i, fila in enumerate(lector):
        if i < 6:  # Cabecera + 5 filas
            print(fila)

#Resultado esperado
# dni,nombre,edad,ciudad,telefono
#12399872C,Ana Hernández Alonso,49,Elche,658831195
#13419968C,Alejandro López Jiménez,79,Vitoria,941377996
#13904940R,Elena Pérez Pérez,25,Vigo,739501538
#16462229W,Elena Martínez Hernández,23,Valladolid,933331997
#17634862A,Pablo Muñoz Gutiérrez,76,Sevilla,948070615
             
