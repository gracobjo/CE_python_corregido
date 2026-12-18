import numpy as np
import pandas as pd

# 1. Definición de constantes (en MAYÚSCULAS según PEP 8)
ANIOS = [2021, 2022, 2023, 2024, 2025]
PROVINCIAS = [
    "Ávila", "Burgos", "León", "Palencia", "Salamanca",
    "Segovia", "Soria", "Valladolid", "Zamora",
]
NUM_DIAS = 365
NUM_PRODUCTOS = 10

# 2. Crear la matriz 4D con NumPy
rng = np.random.default_rng(seed=42)
ventas_4d = rng.integers(
    low=0, high=51, size=(len(ANIOS), NUM_DIAS, len(PROVINCIAS), NUM_PRODUCTOS)
)

print(f"Forma (shape) de la matriz 4D: {ventas_4d.shape}")
print(f"Dimensiones (ndim): {ventas_4d.ndim}")
print(f"Total de registros numéricos (size): {ventas_4d.size}")

# 3. Transformar el eje de productos a texto "p1;p2;...;p10" en una sola operación
cadenas_3d = np.array(
    [";".join(map(str, fila))
     for fila in ventas_4d.reshape(-1, NUM_PRODUCTOS)],
    dtype=object
).reshape(ventas_4d.shape[:-1])

# 4. Exportar CSV individual por año y construir la lista para el consolidado
dfs_anuales = []
for anio, matriz_anio in zip(ANIOS, cadenas_3d):
    df_anio = pd.DataFrame(matriz_anio, columns=PROVINCIAS)
    df_anio.to_csv(f"ventas_cyl_{anio}.csv", index=False, encoding="utf-8")

    # Añadimos 'anio' y 'dia' solo para el consolidado sin mutar el CSV anual
    dfs_anuales.append(
        df_anio.assign(anio=anio, dia=np.arange(1, NUM_DIAS + 1))
        [["anio", "dia", *PROVINCIAS]]
    )

df_total = pd.concat(dfs_anuales, ignore_index=True)
df_total.to_csv("ventas_cyl_2021_2025.csv", index=False, encoding="utf-8")

# 5. Estadísticas rápidas de verificación
print("\nVentas totales por año (sumando días, provincias y productos):")
for anio, total in zip(ANIOS, ventas_4d.sum(axis=(1, 2, 3))):
    print(f"  {anio}: {total:,} unidades")

print("\nVentas totales por provincia (2021-2025):")
for prov, total in zip(PROVINCIAS, ventas_4d.sum(axis=(0, 1, 3))):
    print(f"  {prov}: {total:,} unidades")

print("\nMuestra del CSV de 2025 (primeras 3 filas, 3 primeras provincias):")
df_2025 = pd.read_csv("ventas_cyl_2025.csv")
print(df_2025.iloc[:3, :3].to_string(index=False))