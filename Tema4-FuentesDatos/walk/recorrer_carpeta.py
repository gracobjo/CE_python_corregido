import os
from pathlib import Path

ruta_carpeta = Path(__file__).resolve().parents[2] / "Tema3-InterfacesGraficas"

total_archivos = 0
total_ipynb = 0

# 🚫 Nombres exactos (respeta mayúsculas/minúsculas)
carpetas_ignoradas = ['Ejercicios', 'ejercicios_mios']

for directorio_actual, carpetas, archivos in os.walk(ruta_carpeta):
    
    # Excluir carpetas
    carpetas[:] = [c for c in carpetas if c not in carpetas_ignoradas]
    
    # Contar archivos
    total_archivos += len(archivos)
    
    for archivo in archivos:
        if archivo.endswith('.ipynb'):
            total_ipynb += 1

print(f"Total de archivos encontrados (sin carpetas ignoradas): {total_archivos}")
print(f"Total de archivos .ipynb encontrados: {total_ipynb}")