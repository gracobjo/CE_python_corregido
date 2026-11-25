import os
from pathlib import Path

# 1. Ruta absoluta a la nueva carpeta

carpeta = Path(__file__).resolve().parents[2]

# La carpeta raíz del proyecto está dos niveles por encima de este script.

# 2. Diccionario para agrupar los archivos por su tipo (extensión)
archivos_por_tipo = {}

# Usamos os.walk para que recorra TODAS las subcarpetas de CE_Python-1
for directorio_actual, subcarpetas, archivos in os.walk(carpeta):
    
    # 🚫 Excluir carpetas que no nos interesan (añadido .git)
    carpetas_ignoradas = ['.venv', '.venv-1', '.idea', '__pycache__', '.git']
    
    # El truco mágico para que os.walk no entre en esas carpetas
    subcarpetas[:] = [c for c in subcarpetas if c not in carpetas_ignoradas]
    
    for archivo in archivos:
        ruta_completa = os.path.join(directorio_actual, archivo)
        
        tamaño = os.path.getsize(ruta_completa)
        
        # Obtenemos la extensión y la pasamos a minúsculas
        _, extension = os.path.splitext(archivo)
        extension = extension.lower() if extension else "(sin extensión)"
        
        # Agrupamos por tipo
        if extension not in archivos_por_tipo:
            archivos_por_tipo[extension] = []
            
        archivos_por_tipo[extension].append({"nombre": ruta_completa, "tamaño": tamaño})

# 3. Ordenar los TIPOS de archivo alfabéticamente
tipos_ordenados = sorted(archivos_por_tipo.keys())

# 4. Ordenar los ARCHIVOS dentro de cada tipo por TAMAÑO (de mayor a menor)
for tipo in tipos_ordenados:
    archivos_por_tipo[tipo].sort(key=lambda x: x["tamaño"], reverse=True)

# --- MOSTRAR RESULTADOS ---

print("="*60)
print("LISTA AGRUPADA POR TIPO Y ORDENADA POR TAMAÑO")
print("="*60)

for tipo in tipos_ordenados:
    print(f"\nArchivos tipo: {tipo}")
    print("-" * 40)
    
    for archivo in archivos_por_tipo[tipo]:
        # Mostramos la ruta completa para saber en qué carpeta está
        print(f"  {archivo['nombre']}  ->  {archivo['tamaño']:,} bytes".replace(',', '.'))