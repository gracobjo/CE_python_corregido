# Manual Práctico de NumPy para Análisis de Datos (Guía Completa)

Este manual está diseñado para trasladarse directamente a un Jupyter Notebook (`.ipynb`). Cada bloque incluye la explicación de la sintaxis, sus opciones/parámetros principales, su utilidad en el análisis de datos real y código ejecutable autocontenido.

```python
import numpy as np
```

---

## Bloque 1: Carga y Exportación de Datasets (E/S)

### 1. `np.loadtxt()` vs. `np.genfromtxt()`

* **`np.loadtxt()`**: Rápida, ideal para archivos de texto o CSV **limpios y homogéneos** (un solo tipo de dato, sin celdas vacías).
* **`np.genfromtxt()`**: Flexible, diseñada para datasets **incompletos o heterogéneos** (permite gestionar nulos, cabeceras y tipos mixtos).

| Característica | `np.loadtxt` | `np.genfromtxt` |
| :--- | :--- | :--- |
| **Valores faltantes** | Lanza un error (`ValueError`) | Los convierte a `np.nan` o usa `filling_values` |
| **Tipos mixtos** | Exige un solo tipo (ej. todo `float`) | Soporta texto y números (`dtype=None`) |
| **Cabeceras** | Solo permite saltarlas (`skiprows`) | Puede leerlas como nombres de columna (`names=True`) |
| **Velocidad** | Más rápida | Más lenta (hace dos pasadas para inferir tipos) |

```python
# --- Opción A: CSV limpio y solo numérico con np.loadtxt ---
# datos_num = np.loadtxt("datos_limpios.csv", delimiter=",", skiprows=1)

# --- Opción B: CSV con cabeceras, tipos mixtos y nulos con np.genfromtxt ---
# Creamos un CSV de ejemplo en memoria/disco para probar ambos
contenido_csv = """capital,fecha,temperatura
Ávila,2024-01-01,8.5
Burgos,2024-01-02,NA
León,2024-01-03,?
Salamanca,2024-01-04,
"""
with open("ejemplo_basico.csv", "w", encoding="utf-8") as f:
    f.write(contenido_csv)

data = np.genfromtxt(
    "ejemplo_basico.csv",
    delimiter=",",
    names=True,                             # 1.ª fila como nombres de columna (array estructurado)
    dtype=None,                             # Detecta automáticamente int, float o str por columna
    encoding="utf-8",                       # Evita que los textos se lean como bytes (b'texto')
    missing_values=["", "NA", "null", "?"], # Cadenas que se considerarán nulas
    filling_values=np.nan                   # Valor de relleno (o un número fijo como 0)
)

print("Array estructurado:\n", data)
print("Acceso por nombre de columna:", data["capital"])
print("Temperaturas:", data["temperatura"])
```

> **Nota sobre otras librerías:** Si trabajas con archivos muy grandes y tipos mixtos, conviene leerlos con Pandas (`pd.read_csv()`) o Hugging Face Datasets y extraer el array subyacente con `.to_numpy()` o `.with_format("numpy")`.

---

### 2. `np.savetxt()`, `np.save()`, `np.load()` y `np.savez_compressed()`

Permiten exportar datasets procesados en formato de texto legible (`.csv`) o en formato binario rápido nativo de NumPy (`.npy` / `.npz`).

```python
# 1. Exportar a CSV legible (Excel, Pandas, R, SQL)
np.savetxt(
    "datos_limpios.csv",
    data,
    delimiter=",",
    fmt="%s,%s,%.1f",                   # Formato exacto de cada columna
    header="capital,fecha,temperatura", # Cabecera en la primera línea
    comments="",                        # Evita que NumPy añada '#' delante de la cabecera
    encoding="utf-8"                    # Preserva tildes ('Ávila', 'León')
)

# 2. Exportar un único array a formato binario nativo (.npy) - conserva dtypes y nombres
np.save("datos_limpios.npy", data)
data_recuperada = np.load("datos_limpios.npy")

# 3. Guardar múltiples arrays juntos en un único archivo comprimido (.npz)
resumen_prueba = np.array([1.0, 2.0, 3.0])
np.savez_compressed("proyecto_cyl.npz", datos=data, resumen=resumen_prueba)

archivo_npz = np.load("proyecto_cyl.npz")
print("Claves guardadas en el .npz:", list(archivo_npz.keys()))
```

---

## Bloque 2: Creación y Generación de Arrays

### 3. `np.array()`

Convierte estructuras nativas de Python (listas o tuplas) en un `ndarray` homogéneo de alto rendimiento.

```python
ventas = np.array([150.5, 230.0, 95.8, 410.2], dtype=np.float64)
print("Array:", ventas, "| Tipo:", ventas.dtype)
```

### 4. `np.zeros()` y `np.ones()`

Generan arrays rellenos de ceros o unos. `np.zeros()` también permite definir **arrays estructurados** (tablas con tipos mixtos por columna) indicando una lista de tuplas en `dtype`.

```python
# Matriz numérica 3x4 de ceros y vector de 5 unos
acumulador = np.zeros((3, 4))
pesos = np.ones(5)

# Array estructurado vacío para almacenar una tabla resumen
estructura = [("capital", "<U10"), ("minima", "f8"), ("maxima", "f8"), ("media", "f8")]
tabla_vacia = np.zeros(3, dtype=estructura)
print("Tabla resumen vacía:\n", tabla_vacia)
```

### 5. `np.arange()` y `np.linspace()`

Crean secuencias numéricas regulares: `arange` trabaja por **paso**; `linspace` trabaja por **número total de puntos**.

```python
dias = np.arange(1, 31, 5)           # [1, 6, 11, 16, 21, 26]
porcentajes = np.linspace(0, 1, 5)   # [0., 0.25, 0.5, 0.75, 1.]
print("Días:", dias, "| Porcentajes:", porcentajes)
```

### 6. Generador Aleatorio: `rng.normal()`, `rng.integers()`, `rng.shuffle()` y `np.random.permutation()`

Generan datos sintéticos reproducibles mediante una semilla (`seed`) y permiten barajar datasets.

```python
rng = np.random.default_rng(seed=42)

ingresos_sim = rng.normal(loc=100, scale=15, size=5).round(2)
cantidades = rng.integers(low=1, high=10, size=(2, 3))

# Barajar in-place con rng.shuffle()
lista = np.arange(5)
rng.shuffle(lista)

# Generar una permutación de índices sin modificar el original (ideal para train/test split)
indices_barajados = np.random.permutation(len(ingresos_sim))
print("Ingresos barajados:", ingresos_sim[indices_barajados])
```

---

## Bloque 3: Inspección, Redimensionamiento y Partición

### 7. `.shape`, `.ndim`, `.size` y `.dtype`

Atributos (sin paréntesis) para auditar la estructura y tipos en memoria.

```python
matriz = np.zeros((4, 6))
print(f"Forma: {matriz.shape} | Dimensiones: {matriz.ndim} | Total elementos: {matriz.size} | Tipo: {matriz.dtype}")
```

### 8. `.reshape()`, `.flatten()`, `.ravel()` y `.T`

Reorganizan las dimensiones sin alterar los datos subyacentes.

```python
serie = np.arange(1, 13)          # (12,)
tabla = serie.reshape(3, 4)       # (3, 4)
columna = serie.reshape(-1, 1)    # (12, 1) -> -1 calcula automáticamente las filas
transpuesta = tabla.T             # (4, 3) -> intercambia filas por columnas
plano = tabla.flatten()           # (12,)  -> copia 1D (ravel() devuelve vista más rápida)

print("Tabla 3x4:\n", tabla)
print("Transpuesta 4x3:\n", transpuesta)
```

### 9. `np.concatenate()`, `np.vstack()`, `np.hstack()` y `np.split()`

Unen o dividen arrays a lo largo de un eje.

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

vertical = np.vstack((a, b))    # Forma (4, 2)
horizontal = np.hstack((a, b))  # Forma (2, 4)

# Partir un array en 2 mitades iguales (o por índices específicos [1, 3])
parte1, parte2 = np.split(vertical, 2)
print("Parte 1:\n", parte1)
print("Parte 2:\n", parte2)
```

---

## Bloque 4: Filtrado, Texto, Fechas y Limpieza de Nulos (`NaN`)

### 10. Slicing y Máscaras Booleanas

Extraen subconjuntos por posición (`data[0:10, 1:4]`) o por condición usando `&` (Y), `|` (O) y `~` (NO) con paréntesis obligatorios.

```python
datos_2d = np.array([
    [1, 30, 100],
    [2, 65, 200],
    [3, 80, 150]
])

# Filas donde la segunda columna (índice 1) es mayor a 50
filtrado = datos_2d[datos_2d[:, 1] > 50]
print("Filtrado condicional:\n", filtrado)
```

### 11. `np.isnan()`, `np.nan_to_num()` y `.any(axis=1)`

Detectan nulos (`np.nan`), los imputan por un valor fijo o **eliminan filas incompletas**.

```python
matriz_nan = np.array([
    [10.0, 20.0],
    [30.0, np.nan],
    [50.0, 60.0]
])

# Opción A: Reemplazar NaN por 0.0
sin_nulos = np.nan_to_num(matriz_nan, nan=0.0)

# Opción B: Eliminar cualquier fila que contenga al menos un NaN
filas_completas = matriz_nan[~np.isnan(matriz_nan).any(axis=1)]

print("Imputada con 0:\n", sin_nulos)
print("Solo filas completas:\n", filas_completas)
```

### 12. `np.where()`, `np.select()` y `np.clip()`

Lógica condicional vectorizada (`if/else`, `if/elif/else`) y acotación de *outliers*.

```python
notas = np.array([4.5, 7.2, 8.9, 3.0])
estado = np.where(notas >= 5.0, "Aprobado", "Suspenso")

ingresos = np.array([12000, 28000, 55000, 90000])
segmento = np.select(
    [ingresos < 20000, (ingresos >= 20000) & (ingresos < 60000), ingresos >= 60000],
    ["Bajo", "Medio", "Alto"],
    default="Desconocido"
)

sensores = np.array([-5, 12, 38, 140])
acotados = np.clip(sensores, a_min=0, a_max=50)

print("Estado:", estado, "| Segmento:", segmento, "| Acotados:", acotados)
```

### 13. Módulo `np.char` y `np.isin()` (Filtrado de Texto y Pertenencia)

Permiten limpiar espacios (`strip`), buscar prefijos (`startswith`) y comprobar si los valores pertenecen a una lista (`isin`) sin bucles.

```python
fechas_txt = np.array([" 2024-03-01", "", "2024-03-05", "2024-04-01"])

# Limpiar espacios en blanco y descartar celdas vacías
fechas_limpias = np.char.strip(fechas_txt)
solo_validas = fechas_limpias[fechas_limpias != ""]

# Filtrar por prefijo (todo marzo)
marzo = solo_validas[np.char.startswith(solo_validas, "2024-03-")]

# Comprobar pertenencia exacta a un conjunto de valores
dias_objetivo = ("2024-03-01", "2024-03-02", "2024-03-05")
coinciden = solo_validas[np.isin(solo_validas, dias_objetivo)]

print("Marzo:", marzo, "| Coinciden con lista:", coinciden)
```

### 14. Fechas nativas: `.astype("datetime64[D]")` y `np.datetime64()`

Permiten convertir cadenas ISO (`YYYY-MM-DD`) en fechas reales para comparar con `>=`, `<=` y ordenar cronológicamente.

```python
fechas_dt = solo_validas.astype("datetime64[D]")
inicio = np.datetime64("2024-03-01")
fin = np.datetime64("2024-03-07")

en_rango = fechas_dt[(fechas_dt >= inicio) & (fechas_dt <= fin)]
print("Fechas en rango:", en_rango)
```

---

## Bloque 5: Estadística, Ordenación y Acumulación

### 15. `.sum()`, `.mean()`, `.min()`, `.max()`, `.std()` y variantes `nan*`

* `axis=0`: Opera verticalmente (columna a columna).
* `axis=1`: Opera horizontalmente (fila a fila).
* Variantes `np.nanmean()`, `np.nansum()`, `np.nanstd()`: Ignoran `np.nan`.

```python
# Normalización Z-score vectorizada de una columna: (col - media) / desv
col = np.array([10.0, 20.0, 30.0, 40.0])
col_norm = (col - col.mean()) / col.std()

mediciones = np.array([12.0, 15.0, np.nan, 18.0])
print("Normalizada:", col_norm.round(2))
print("Media ignorando NaN:", np.nanmean(mediciones))
```

### 16. `np.percentile()`, `np.unique()`, `np.argmax()` y `np.diff()` / `np.cumsum()`

```python
tiempos = np.array([120, 135, 128, 890, 125])
p50, p95 = np.percentile(tiempos, [50, 95])
idx_max = np.argmax(tiempos)  # Índice del valor máximo (3 -> 890)

encuestas = np.array(["Sí", "No", "Sí", "Sí"])
valores, conteos = np.unique(encuestas, return_counts=True)

print(f"P50: {p50} | P95: {p95} | Índice máximo: {idx_max}")
print("Frecuencias:", dict(zip(valores, conteos)))
print("Variaciones (diff):", np.diff(tiempos), "| Acumulado (cumsum):", np.cumsum(tiempos))
```

### 17. Ordenación Indirecta y Multinivel: `np.argsort()` y `np.lexsort()`

* `np.argsort()`: Devuelve los índices que ordenan un array según **un criterio**.
* `np.lexsort((clave_secundaria, clave_primaria))`: Ordena por **múltiples columnas** (las claves se pasan en **orden inverso**).

```python
ciudades = np.array(["León", "Burgos", "León", "Burgos"])
fechas_c = np.array(["2024-01-02", "2024-01-02", "2024-01-01", "2024-01-01"], dtype="datetime64[D]")

# Ordenar primero por ciudad (primaria) y luego por fecha (secundaria)
idx_lex = np.lexsort((fechas_c, ciudades))
print("Ordenado por ciudad y fecha:\n", list(zip(ciudades[idx_lex], fechas_c[idx_lex])))
```

### 18. `np.maximum.accumulate()` (Propagación hacia adelante / *Forward Fill*)

Permite arrastrar el último valor válido conocido hacia los `np.nan` siguientes sin necesidad de bucles.

```python
temps = np.array([10.0, np.nan, np.nan, 14.0, np.nan])
# 1. Guardar el índice donde no hay NaN, y 0 donde hay NaN
idx = np.where(~np.isnan(temps), np.arange(len(temps)), 0)
# 2. Propagar hacia adelante el último índice válido
idx_validos = np.maximum.accumulate(idx)
temps_ffill = temps[idx_validos]

print("Tras forward fill:", temps_ffill)
```

---

## Bloque 6: Caso Práctico Integrador (Temperaturas de Castilla y León)

Este flujo completo combina **generación de CSV sucio y desordenado (366 filas)**, limpieza de fechas vacías, ordenación multinivel (`lexsort`), imputación por provincia (*forward fill* + respaldo de media), tabla resumen y exportación.

```python
import numpy as np
from datetime import date, timedelta

# 1. Generar dataset "sucio" y desordenado (365 días + cabecera = 366 filas)
capitales = [
    "Ávila", "Burgos", "León", "Palencia", "Salamanca",
    "Segovia", "Soria", "Valladolid", "Zamora"
]
inicio = date(2024, 1, 1)
rng = np.random.default_rng(42)

filas = []
for dia in range(365):
    fecha_actual = (inicio + timedelta(days=dia)).isoformat()
    capital = capitales[dia % len(capitales)]
    temp = round(14 + 10 * np.sin((dia - 100) * 2 * np.pi / 365) + rng.normal(0, 2), 1)
    if dia in (10, 45, 120):
        fecha_actual = ""             # Simulamos fechas en blanco
    valor_temp = "" if dia in (4, 80) else str(temp)
    filas.append(f"{capital},{fecha_actual},{valor_temp}\n")

rng.shuffle(filas)
with open("temperaturas_cyl_sucio.csv", "w", encoding="utf-8") as f:
    f.write("capital,fecha,temperatura\n")
    f.writelines(filas)

# 2. Cargar con genfromtxt y eliminar filas sin fecha
data = np.genfromtxt("temperaturas_cyl_sucio.csv", delimiter=",", names=True, dtype=None, encoding="utf-8")
data_limpia = data[np.char.strip(data["fecha"]) != ""]

# 3. Ordenar por capital (primaria) y fecha (secundaria) usando lexsort
fechas_dt = data_limpia["fecha"].astype("datetime64[D]")
idx_ord = np.lexsort((fechas_dt, data_limpia["capital"]))
data_combinada = data_limpia[idx_ord]

# 4. Forward fill independiente por provincia (con media provincial si falla el primer día)
temps = data_combinada["temperatura"]
caps_ord = data_combinada["capital"]

for cap in np.unique(caps_ord):
    idx_prov = np.where(caps_ord == cap)[0]
    temps_prov = temps[idx_prov]
    if np.isnan(temps_prov[0]):
        temps_prov[0] = round(np.nanmean(temps_prov), 1)
    idx_locales = np.where(~np.isnan(temps_prov), np.arange(len(temps_prov)), 0)
    temps[idx_prov] = temps_prov[np.maximum.accumulate(idx_locales)]

# 5. Reordenar cronológicamente todo el dataset
data_final = data_combinada[np.argsort(data_combinada["fecha"].astype("datetime64[D]"))]

# 6. Filtrar los 7 primeros días de marzo usando datetime64
f_final = data_final["fecha"].astype("datetime64[D]")
primeros_7_marzo = data_final[(f_final >= np.datetime64("2024-03-01")) & (f_final <= np.datetime64("2024-03-07"))]
print("Nulos restantes:", np.isnan(data_final["temperatura"]).sum())
print("Primeros 7 días de marzo:\n", primeros_7_marzo)

# 7. Tabla resumen por provincia (mínima, máxima y media)
capitales_unicas = np.unique(data_final["capital"])
estructura_resumen = [("capital", data_final["capital"].dtype), ("minima", "f8"), ("maxima", "f8"), ("media", "f8")]
resumen = np.zeros(len(capitales_unicas), dtype=estructura_resumen)

for i, cap in enumerate(capitales_unicas):
    t = data_final["temperatura"][data_final["capital"] == cap]
    resumen[i] = (cap, round(np.min(t), 1), round(np.max(t), 1), round(np.mean(t), 1))

print(f"\n{'CAPITAL':<12} | {'MÍN (°C)':>8} | {'MÁX (°C)':>8} | {'MEDIA (°C)':>10}")
print("-" * 46)
for f in resumen:
    print(f"{f['capital']:<12} | {f['minima']:>8.1f} | {f['maxima']:>8.1f} | {f['media']:>10.1f}")

# 8. Exportar dataset limpio y resumen
np.savetxt("temperaturas_cyl_limpio.csv", data_final, delimiter=",", fmt="%s,%s,%.1f",
           header="capital,fecha,temperatura", comments="", encoding="utf-8")
np.savez_compressed("proyecto_cyl.npz", datos=data_final, resumen=resumen)
```