import csv
from pathlib import Path

recursos = Path(__file__).resolve().parents[1] / "recursos"
ruta_entrada = recursos / "personas_100.csv"
ruta_salida = recursos / "personas_filtradas.csv"

# 1. Configurar el filtro: [] no limita; una edad es exacta y dos edades
# definen un intervalo inclusivo. La lista de ciudades acepta varios valores.
filtro = {
    "edad": [25,61],
    "ciudad": ['Valladolid']
}
edades = filtro["edad"]
ciudades = filtro["ciudad"]

if len(edades) > 2:
    raise ValueError("El filtro de edad debe tener 0, 1 o 2 valores.")
if len(edades) == 2 and edades[0] > edades[1]:
    raise ValueError("La edad mínima no puede ser mayor que la edad máxima.")

# 2. Leer el CSV original
registros_filtrados = []

with open(ruta_entrada, "r", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    
    for fila in lector:
        # Convertir la edad a entero para comparar correctamente
        edad_fila = int(fila["edad"])
        ciudad_fila = fila["ciudad"]
        
        if not edades:
            edad_ok = True
        elif len(edades) == 1:
            edad_ok = edad_fila == edades[0]
        else:
            edad_ok = edades[0] <= edad_fila <= edades[1]

        ciudad_ok = not ciudades or ciudad_fila in ciudades
        
        if edad_ok and ciudad_ok:
            registros_filtrados.append(fila)

# Ordenar por edad ascendente y, dentro de cada edad, por ciudad.
registros_filtrados.sort(key=lambda fila: (int(fila["edad"]), fila["ciudad"]))

# 3. Escribir el CSV filtrado
columnas = ["dni", "nombre", "edad", "ciudad", "telefono"]

with open(ruta_salida, "w", newline="", encoding="utf-8") as archivo:
    escritor = csv.DictWriter(archivo, fieldnames=columnas)
    escritor.writeheader()
    escritor.writerows(registros_filtrados)

print(f"Fichero 'personas_filtradas.csv' creado con {len(registros_filtrados)} registros.")
print(f"   De un total de 100, se han filtrado {len(registros_filtrados)} que cumplen:")
print(f"   - Edad: {filtro['edad']}")
print(f"   - Ciudad: {filtro['ciudad']}")
print("   - Ordenación: edad de menor a mayor y ciudad dentro de cada edad")

# 4. Mostrar todos los registros del resultado
print("\n--- Todos los registros filtrados ---")
with open(ruta_salida, "r", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        print(f"{fila['dni']} | {fila['nombre']:<30} | {fila['edad']} | {fila['ciudad']:<12} | {fila['telefono']}")