from pathlib import Path

recursos = Path(__file__).resolve().parent / "recursos"

# BLOQUE 1: El diccionario de datos. Crear los 3 ficheros con 5 líneas cada uno
#Lo usamos solo para crear los ficheros de prueba rápidamente, sin tener que escribirlos a mano.
ficheros_prueba = {
    recursos / "f1.txt": [
        "F1 - Línea 1: Manzana",
        "F1 - Línea 2: Pera",
        "F1 - Línea 3: Naranja",
        "F1 - Línea 4: Plátano",
        "F1 - Línea 5: Uva"
    ],
    recursos / "f2.txt": [
        "F2 - Línea 1: Rojo",
        "F2 - Línea 2: Verde",
        "F2 - Línea 3: Azul",
        "F2 - Línea 4: Amarillo",
        "F2 - Línea 5: Negro"
    ],
    recursos / "f3.txt": [
        "F3 - Línea 1: Lunes",
        "F3 - Línea 2: Martes",
        "F3 - Línea 3: Miércoles",
        "F3 - Línea 4: Jueves",
        "F3 - Línea 5: Viernes"
    ]
}

#BLOQUE 2: El bucle que crea los ficheros
for ruta, lineas in ficheros_prueba.items():
    with open(ruta, "w", encoding="utf-8") as f:
        f.write("\n".join(lineas))

#Paso 2: La función que hace el trabajo
def extraer_lineas(lista_archivos, lista_numeros, fichero_salida=recursos / "resultado.txt"):
    """
    Extrae las líneas indicadas (numeradas desde 1) de cada fichero
    y las escribe en un fichero de salida.
    """
    with open(fichero_salida, "w", encoding="utf-8") as salida:
        for archivo in lista_archivos:
            salida.write(f"=== Contenido de {archivo} ===\n")
            
            with open(archivo, "r", encoding="utf-8") as entrada:
                lineas = entrada.readlines()
                
                for num in lista_numeros:
                    # Convertimos de base 1 (humano) a base 0 (Python)
                    indice = num - 1
                    
                    # Validamos que la línea exista en el fichero
                    if indice < len(lineas):
                        salida.write(f"Línea {num}: {lineas[indice]}")
                    else:
                        salida.write(f"Línea {num}: [NO EXISTE - el fichero tiene {len(lineas)} líneas]\n")
            
            salida.write("\n")
    
    print(f"✓ Fichero creado: {fichero_salida}")


# --- Llamada a la función ---
lista_archivos = [recursos / "f1.txt", recursos / "f2.txt", recursos / "f3.txt"]
lista_numeros = [1, 4, 2]

extraer_lineas(lista_archivos, lista_numeros)        

#resultado
with open(recursos / "resultado.txt", "r", encoding="utf-8") as f:
    print(f.read())