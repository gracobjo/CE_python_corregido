from pathlib import Path

ruta_fichero = Path(__file__).resolve().parent / "recursos" / "fichero01-ejemplo.txt"

# 1. Creamos un fichero de prueba
"""with open(ruta_fichero, "w", encoding="utf-8") as f:
    f.write("Hola mundo\n")         # 11 bytes (incluyendo el salto de línea)
    f.write("Esto es una prueba\n") # 20 bytes
    f.write("Fin\n")                # 4 bytes"""

with open(ruta_fichero, "r", encoding="utf-8") as archivo:
       for linea in archivo:
           if len(linea) > 5:  # Aquí puedes poner TUS propias condiciones
               print(linea.strip())

"""
# 2. readlines() SIN parámetros: Lee todas las líneas y devuelve una LISTA
print("--- Ejemplo 1: readlines() sin parámetros ---")
with open(ruta_fichero, "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines()
    print(lineas)
    # Salida: ['Hola mundo\n', 'Esto es una prueba\n', 'Fin\n']


# 3. readlines() CON parámetro (hint): 
print("\n--- Ejemplo 2: readlines(10) ---")
with open(ruta_fichero, "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines(10)
    print(lineas)
    # Salida: ['Hola mundo\n']
    # Explicación: Python intenta leer 10 bytes. La primera línea son 11 bytes. 
    # Como no corta las líneas por la mitad, lee la primera completa y se detiene.


# 4. readlines() CON un número mayor
print("\n--- Ejemplo 3: readlines(15) ---")
with open(ruta_fichero, "r", encoding="utf-8") as archivo:
    lineas = archivo.readlines(15)
    print(lineas)
    # Salida: ['Hola mundo\n', 'Esto es una prueba\n']
    # Explicación: 11 bytes de la primera línea no llegan a 15, así que lee la siguiente.
    # 11 + 20 = 31 bytes. Ya supera los 15, así que se detiene aquí.


# 5. Recorrer la lista de líneas con un bucle
print("\n--- Ejemplo 4: Iterar sobre readlines() ---")
with open(ruta_fichero, "r", encoding="utf-8") as archivo:
    for linea in archivo.readlines():
        print(linea, end="")  # end="" evita el doble salto de línea """