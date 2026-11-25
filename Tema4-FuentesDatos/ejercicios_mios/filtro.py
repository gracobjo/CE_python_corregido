import csv
import random
from pathlib import Path

# Listas de datos para generar nombres y apellidos realistas
nombres = ["Ana", "Luis", "Marta", "Carlos", "Elena", "Jorge", "Sofía", "Pablo", "Laura", "Diego",
           "Cristina", "Javier", "Isabel", "Alejandro", "Rosa", "Miguel", "Carmen", "Francisco", "Lucía", "Andrés"]

apellidos = ["García", "Rodríguez", "Martínez", "López", "González", "Hernández", "Pérez", "Sánchez",
             "Ramírez", "Torres", "Flores", "Rivera", "Gómez", "Díaz", "Cruz", "Morales", "Ortiz", "Gutiérrez"]

ciudades = ["Madrid", "Valladolid", "Barcelona", "Valencia", "Sevilla", "Zaragoza", "Málaga", "Bilbao",
            "Vigo", "Alicante", "Murcia", "Palma", "Tarrasa", "Elche", "Vitoria"]

# Función para calcular la letra del DNI
def letra_dni(numero):
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    return letras[int(numero) % 23]

# Generar 100 registros
registros = []
for i in range(100):
    dni_numero = str(random.randint(10000000, 99999999))
    dni = dni_numero + letra_dni(dni_numero)
    
    nombre = random.choice(nombres)
    apellido1 = random.choice(apellidos)
    apellido2 = random.choice(apellidos)
    nombre_completo = f"{nombre} {apellido1} {apellido2}"
    
    # Edades variadas, pero aseguramos bastantes de 30 y 50 para que el filtro tenga resultados
    if i < 15:
        edad = 30
    elif i < 30:
        edad = 50
    else:
        edad = random.randint(18, 80)
    
    # Ciudades variadas, pero aseguramos bastantes de Madrid y Valladolid
    if i < 20:
        ciudad = "Madrid"
    elif i < 35:
        ciudad = "Valladolid"
    else:
        ciudad = random.choice(ciudades)
    
    telefono = f"{random.randint(600000000, 699999999)}"
    
    registros.append({
        "dni": dni,
        "nombre": nombre_completo,
        "edad": str(edad),
        "ciudad": ciudad,
        "telefono": telefono
    })

# Escribir el CSV
columnas = ["dni", "nombre", "edad", "ciudad", "telefono"]
ruta_csv = Path(__file__).resolve().parents[1] / "recursos" / "personas_100.csv"

with open(ruta_csv, "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=columnas)
    escritor.writeheader()
    escritor.writerows(registros)

print(f"Fichero 'personas_100.csv' creado con {len(registros)} registros.")