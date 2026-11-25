import os
from pathlib import Path

# 1. Definimos los ficheros REALES que tienes en la carpeta
lista_archivos = ["f1.txt", "f2.txt", "f3.txt"]
lista_numeros = [2,4,5]  # Pedimos la línea 2, 4 y 5 de cada fichero

# 2. Calculamos la ruta absoluta de la carpeta recursos
absoluta = str(Path(__file__).resolve().parent / "recursos")

# 3. Lista donde guardaremos las líneas antes de escribirlas
lineas_finales = []

# 4. Recorremos los ficheros
for i in lista_archivos:
    nombre_completo = os.path.join(absoluta, i)
    
    # Comprobamos que el fichero existe
    if os.path.isfile(nombre_completo):
        # Añadimos un separador para saber de qué fichero viene cada línea
        lineas_finales.append(f"--- Líneas extraídas de {i} ---\n")
        
        with open(nombre_completo, "r", encoding="utf-8") as archivo:
            # Leemos todas las líneas del fichero
            lineas = archivo.readlines()
            
            # Por cada número solicitado, extraemos la línea
            for l in lista_numeros:
                indice = l - 1  # Restamos 1 porque Python empieza en 0
                
                # Validamos que la línea exista para evitar errores
                if indice < len(lineas):
                    lineas_finales.append(lineas[indice])
                else:
                    lineas_finales.append(f"[La línea {l} no existe en {i}]\n")
    else:
        print(f"⚠️ El fichero {i} no existe en la carpeta recursos.")

# 5. Escribimos todas las líneas acumuladas en el fichero de salida
ruta_salida = os.path.join(absoluta, "fichero_lineas.txt")

with open(ruta_salida, "w", encoding="utf-8") as archivo:
    archivo.writelines(lineas_finales)

print(f"✅ Fichero generado correctamente en: {ruta_salida}")

# 6. Leemos el resultado para comprobarlo
print("\n--- CONTENIDO DEL FICHERO GENERADO ---")
with open(ruta_salida, "r", encoding="utf-8") as f:
    print(f.read())