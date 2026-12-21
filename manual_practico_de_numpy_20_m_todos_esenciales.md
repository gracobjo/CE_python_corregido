# Manual Práctico de NumPy para Análisis de Datos (20 Métodos Esenciales)

Este manual está diseñado para trasladarse directamente a un Jupyter Notebook (`.ipynb`). Cada bloque incluye la explicación de la sintaxis, su utilidad en el análisis de datos real y código ejecutable autocontenido.

```python
import numpy as np
```

---

## Bloque 1: Creación y Generación de Arrays

### 1. `np.array()`
Convierte estructuras nativas de Python (listas o tuplas) en un `ndarray` homogéneo de alto rendimiento.
* **Sintaxis:** `np.array(objeto, dtype=None)`
* **Uso práctico:** Cargar vectores o matrices pequeñas en memoria definiendo su tipo de dato numérico (`int32`, `float64`, etc.).

```python
ventas_lista = [150.5, 230.0, 95.8, 410.2]
ventas = np.array(ventas_lista, dtype=np.float64)

print("Array:", ventas)
print("Tipo de dato:", ventas.dtype)
```

---

### 2. `np.zeros()` y `np.ones()`
Generan arrays rellenos de ceros o unos con una forma (`shape`) determinada.
* **Sintaxis:** `np.zeros(shape, dtype=float)`
* **Uso práctico:** Inicializar matrices de acumuladores, contadores o máscaras binarias antes de rellenarlas con resultados.

```python
# Matriz de 3 filas x 4 columnas inicializada a 0
acumulador = np.zeros((3, 4))
# Vector de 5 elementos inicializado a 1
pesos = np.ones(5)

print("Matriz de ceros:\n", acumulador)
print("Vector de unos:", pesos)
```

---

### 3. `np.arange()` y `np.linspace()`
Crean secuencias numéricas regulares. `arange` trabaja por **tamaño de paso**; `linspace` trabaja por **número total de puntos**.
* **Sintaxis:** `np.arange(inicio, fin, paso)` | `np.linspace(inicio, fin, num_puntos)`
* **Uso práctico:** Generar índices temporales, ejes para gráficas o rejillas de parámetros.

```python
dias = np.arange(1, 31, 5)           # Del 1 al 30 saltando de 5 en 5
porcentajes = np.linspace(0, 1, 5)   # 5 puntos equidistantes entre 0 y 1 (incluidos)

print("Días:", dias)
print("Porcentajes:", porcentajes)
```

---

### 4. `rng.normal()` y `rng.integers()` (Generador Aleatorio)
Generan datos sintéticos reproducibles mediante una semilla (`seed`).
* **Sintaxis:** `rng = np.random.default_rng(seed)` $\rightarrow$ `rng.normal(loc, scale, size)`
* **Uso práctico:** Simular datasets de prueba, inicializar pesos o realizar muestreos aleatorios (*bootstrapping*).

```python
rng = np.random.default_rng(seed=42)

# 10 muestras con media 100 y desviación típica 15
ingresos_sim = rng.normal(loc=100, scale=15, size=10).round(2)
# Matriz 2x3 de enteros aleatorios entre 1 y 10 (10 excluido)
cantidades = rng.integers(low=1, high=10, size=(2, 3))

print("Ingresos simulados:", ingresos_sim)
print("Cantidades:\n", cantidades)
```

---

## Bloque 2: Inspección y Manipulación de Dimensiones

### 5. `.shape`, `.ndim` y `.size` (Atributos de inspección)
No llevan paréntesis. Permiten auditar la estructura de los datos tras cualquier carga o transformación.
* **Uso práctico:** Verificar que filas y columnas coinciden antes de cruzar datos o entrenar un modelo.

```python
matriz = np.zeros((4, 6))

print("Forma (filas, columnas):", matriz.shape)
print("Número de dimensiones:", matriz.ndim)
print("Total de elementos:", matriz.size)
```

---

### 6. `.reshape()`
Cambia las dimensiones de un array sin modificar sus datos en memoria. El valor `-1` calcula automáticamente la dimensión restante.
* **Sintaxis:** `array.reshape(filas, columnas)`
* **Uso práctico:** Convertir vectores 1D `(N,)` en matrices columna 2D `(N, 1)` para que encajen en algoritmos de *Machine Learning* o permitan *broadcasting*.

```python
serie = np.arange(1, 13)          # Vector 1D de 12 elementos: (12,)
tabla = serie.reshape(3, 4)       # Matriz 3x4: (3, 4)
columna = serie.reshape(-1, 1)    # Matriz columna: (12, 1)

print("Tabla 3x4:\n", tabla)
print("Forma columna:", columna.shape)
```

---

### 7. `.flatten()` y `.ravel()`
Aplanan cualquier matriz multidimensional devolviendo un vector 1D. `flatten()` devuelve una copia segura; `ravel()` devuelve una vista más rápida si es posible.
* **Sintaxis:** `array.flatten()`
* **Uso práctico:** Extraer todos los valores de una matriz de resultados para calcular un histograma global o exportarlos como lista plana.

```python
matriz = np.array([[10, 20], [30, 40]])
plano = matriz.flatten()

print("Vector plano:", plano)
```

---

### 8. `.T` (Transposición)
Intercambia filas por columnas.
* **Sintaxis:** `array.T`
* **Uso práctico:** Reorientar tablas donde las variables vienen en filas en lugar de columnas, o preparar productos matriciales.

```python
# 2 variables x 3 observaciones
datos_fila = np.array([
    [170, 180, 165],  # Altura
    [70,  82,  60]    # Peso
])

# 3 observaciones x 2 variables (formato estándar tabular)
datos_col = datos_fila.T
print("Tabla transpuesta:\n", datos_col)
```

---

### 9. `np.concatenate()`, `np.vstack()` y `np.hstack()`
Unen varios arrays a lo largo de un eje existente (`vstack` apila verticalmente por filas; `hstack` apila horizontalmente por columnas).
* **Sintaxis:** `np.vstack((arr1, arr2))` | `np.hstack((arr1, arr2))`
* **Uso práctico:** Añadir nuevos registros (filas) o incorporar nuevas variables calculadas (columnas) a un dataset.

```python
a = np.array([[1, 2], [3, 4]])
b = np.array([[5, 6], [7, 8]])

vertical = np.vstack((a, b))    # Forma (4, 2)
horizontal = np.hstack((a, b))  # Forma (2, 4)

print("Apilado vertical:\n", vertical)
print("Apilado horizontal:\n", horizontal)
```

---

## Bloque 3: Filtrado, Limpieza y Lógica Condicional

### 10. Indexación Booleana (Máscaras)
Filtra elementos evaluando condiciones lógicas vectorizadas. Se usan `&` (Y), `|` (O) y `~` (NO) con paréntesis obligatorios.
* **Sintaxis:** `array[(condicion_1) & (condicion_2)]`
* **Uso práctico:** Extraer registros válidos o aislar anomalías de un conjunto de datos.

```python
temperaturas = np.array([18.5, -99.0, 22.1, 25.4, 105.0, 19.8])

# Filtrar valores físicamente posibles (entre -20 y 50 grados)
validas = temperaturas[(temperaturas > -20) & (temperaturas < 50)]
print("Temperaturas limpias:", validas)
```

---

### 11. `np.where()`
Evalúa una condición elemento a elemento y asigna un valor si es verdadera y otro si es falsa (equivalente vectorizado a `if/else`).
* **Sintaxis:** `np.where(condicion, valor_si_true, valor_si_false)`
* **Uso práctico:** Imputar errores con `np.nan`, recodificar variables o crear etiquetas categóricas binarias.

```python
notas = np.array([4.5, 7.2, 8.9, 3.0, 5.0])
resultado = np.where(notas >= 5.0, "Aprobado", "Suspenso")

print("Calificaciones:", resultado)
```

---

### 12. `np.select()`
Extiende `np.where()` cuando existen múltiples condiciones encadenadas (`if / elif / else`).
* **Sintaxis:** `np.select(lista_condiciones, lista_valores, default=valor_por_defecto)`
* **Uso práctico:** Segmentar clientes, rangos de edad o niveles de riesgo en múltiples categorías.

```python
ingresos = np.array([12000, 28000, 55000, 90000])

condiciones = [
    ingresos < 20000,
    (ingresos >= 20000) & (ingresos < 60000),
    ingresos >= 60000
]
categorias = ["Bajo", "Medio", "Alto"]

segmento = np.select(condiciones, categorias, default="Desconocido")
print("Segmentos:", segmento)
```

---

### 13. `np.isnan()` y `np.nan_to_num()`
Detectan valores nulos (`np.nan`) o infinitos (`np.inf`) y permiten sustituirlos de forma segura.
* **Sintaxis:** `np.isnan(array)` | `np.nan_to_num(array, nan=0.0)`
* **Uso práctico:** Auditar cuántos datos faltan en una matriz y limpiar valores corruptos antes de operar.

```python
datos = np.array([10.0, np.nan, 25.0, np.nan, 40.0])

num_nulos = np.isnan(datos).sum()
datos_cero = np.nan_to_num(datos, nan=0.0)

print(f"Total de nulos detectados: {num_nulos}")
print("Array sin nulos:", datos_cero)
```

---

### 14. `np.clip()`
Recorta los valores de un array para que no salgan de un intervalo mínimo y máximo definido.
* **Sintaxis:** `np.clip(array, a_min, a_max)`
* **Uso práctico:** Tratar *outliers* extremos (*winsorización*) forzando topes inferiores y superiores sin eliminar registros.

```python
sensores = np.array([-5, 12, 25, 38, 140])
# Limitar lecturas al rango operativo [0, 50]
acotados = np.clip(sensores, a_min=0, a_max=50)

print("Lecturas acotadas:", acotados)
```

---

## Bloque 4: Estadística y Agregaciones por Ejes (`axis`)

### 15. `.sum()`, `.mean()` y `.std()`
Calculan suma, media aritmética y desviación estándar. Con `axis=0` operan por columnas; con `axis=1` operan por filas.
* **Sintaxis:** `array.mean(axis=None)`
* **Uso práctico:** Obtener métricas resumen por variable (columnas) o por individuo/registro (filas).

```python
# 3 tiendas (filas) x 4 trimestres (columnas)
ventas = np.array([
    [100, 120, 110, 140],
    [80,  85,  90,  95],
    [200, 210, 220, 250]
])

print("Total por trimestre (axis=0):", ventas.sum(axis=0))
print("Media por tienda (axis=1):", ventas.mean(axis=1))
```

---

### 16. `np.nanmean()`, `np.nansum()` y `np.nanstd()`
Versiones de las funciones estadísticas que ignoran los `np.nan` en lugar de propagarlos.
* **Sintaxis:** `np.nanmean(array, axis=None)`
* **Uso práctico:** Calcular métricas reales en datasets incompletos sin perder toda la fila o columna.

```python
mediciones = np.array([12.0, 15.0, np.nan, 18.0])

print("Con .mean() normal:", mediciones.mean())         # Devuelve nan
print("Con np.nanmean():", np.nanmean(mediciones))     # Devuelve 15.0
```

---

### 17. `np.percentile()` y `np.quantile()`
Calculan percentiles ($0$ a $100$) o cuantiles ($0$ a $1$) de una distribución.
* **Sintaxis:** `np.percentile(array, [25, 50, 75])`
* **Uso práctico:** Obtener la mediana ($P_{50}$), el rango intercuartílico ($IQR = P_{75} - P_{25}$) o umbrales para detectar valores atípicos.

```python
tiempos_respuesta = np.array([120, 135, 128, 142, 130, 890, 125, 131])

p50, p95 = np.percentile(tiempos_respuesta, [50, 95])
print(f"Mediana (P50): {p50:.1f} ms | Percentil 95: {p95:.1f} ms")
```

---

## Bloque 5: Ordenación, Unicidad y Cálculo Vectorial

### 18. `np.unique()`
Encuentra los valores únicos ordenados de un array y, opcionalmente, cuenta la frecuencia de cada uno.
* **Sintaxis:** `np.unique(array, return_counts=True)`
* **Uso práctico:** Construir tablas de frecuencias absolutas para variables discretas o categóricas.

```python
encuestas = np.array(["Sí", "No", "Sí", "NS/NC", "Sí", "No"])

valores, conteos = np.unique(encuestas, return_counts=True)
for val, cnt in zip(valores, conteos):
    print(f"{val}: {cnt} respuestas")
```

---

### 19. `np.argsort()`
En lugar de devolver el array ordenado, devuelve **los índices** que ordenarían el array de menor a mayor.
* **Sintaxis:** `np.argsort(array)`
* **Uso práctico:** Ordenar una tabla completa basándose en una sola columna o extraer el "Top N" de elementos manteniendo su correspondencia con otros arrays.

```python
productos = np.array(["Teclado", "Monitor", "Ratón", "Portátil"])
precios = np.array([45, 220, 25, 950])

# Índices ordenados de mayor a menor precio ([::-1] invierte el orden)
indices_top = np.argsort(precios)[::-1]

print("Productos de más caro a más barato:", productos[indices_top])
print("Precios ordenados:", precios[indices_top])
```

---

### 20. `np.diff()` y `np.cumsum()`
`np.diff()` calcula la diferencia discreta entre cada elemento y el anterior ($x_i - x_{i-1}$); `np.cumsum()` calcula la suma acumulada.
* **Sintaxis:** `np.diff(array)` | `np.cumsum(array)`
* **Uso práctico:** Calcular variaciones diarias/mensuales en series temporales y totales acumulados a lo largo del tiempo.

```python
ventas_diarias = np.array([100, 120, 115, 150, 180])

variacion = np.diff(ventas_diarias)      # Tiene N-1 elementos
acumulado = np.cumsum(ventas_diarias)    # Tiene N elementos

print("Variación respecto al día anterior:", variacion)
print("Ventas acumuladas:", acumulado)
```