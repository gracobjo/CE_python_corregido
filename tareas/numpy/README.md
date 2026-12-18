# Exploración de ventas 4D de Castilla y León

Este ejercicio analiza las ventas mediante una matriz con cuatro dimensiones:
**año × día del año × provincia × producto**. Los archivos principales están
en esta misma carpeta.

## Archivos de entrada y programas

- [ventas_cyl_completas.csv](ventas_cyl_completas.csv): datos de entrada en
  formato CSV UTF-8. Contiene 193.336 filas de 2021 a 2025, nueve provincias y
  doce productos. Sus columnas son `fecha`, `anio`, `dia`, `provincia`,
  `producto` y `unidades`.
- [generacion_ventas_4d.ipynb](generacion_ventas_4d.ipynb): notebook que lee
  el CSV, construye la matriz, genera el dashboard HTML y llama al script del
  dashboard estático. Sus rutas son relativas al directorio de trabajo.
- [app_ventas_cyl.py](app_ventas_cyl.py): aplicación Streamlit que carga el CSV
  por defecto o permite subir otro. Ofrece filtros por año, días, provincia y
  producto, ajusta la ventana de media móvil y permite descargar un resumen
  filtrado.
- [dashboard_estatico_4d.py](dashboard_estatico_4d.py): script destinado a
  generar una imagen con Matplotlib y Seaborn a partir del mismo CSV.
- [requirements.txt](requirements.txt): versiones de las dependencias de la
  aplicación Streamlit. Para el notebook y el gráfico estático también son
  necesarios `ipykernel`, `matplotlib` y `seaborn`.

Los programas seleccionan los diez productos con más unidades en el conjunto
de entrada, suman los registros que comparten año, día, provincia y producto y
rellenan con cero las combinaciones ausentes mediante `MultiIndex`. Con el CSV
incluido, la matriz tiene forma `(5, 365, 9, 10)`. Un cero rellenado indica
que no había un registro para esa combinación; no demuestra que se vendieran
cero unidades.

El eje de días está limitado a 1–365, también en los años bisiestos: no incluye
el día 366. El CSV incluido tampoco contiene registros del 31 de diciembre de
2024, que sería el día 366 de ese año.

Para subir otro CSV en la aplicación, debe tener las columnas `provincia`,
`producto` y `unidades`, además de `anio` y `dia` o una columna `fecha` que
permita calcularlos. El archivo debe usar UTF-8 y comas como separador.

## Archivos de salida

- [dashboard_ventas_cyl.html](dashboard_ventas_cyl.html): dashboard interactivo
  de Plotly que genera el notebook, con vistas por año, provincia, producto y
  evolución diaria. El HTML carga Plotly desde un CDN, por lo que necesita
  conexión a Internet para visualizarse.
- [dashboard_4d_cyl.png](dashboard_4d_cyl.png): imagen estática que genera el
  script auxiliar. Si se regeneran las salidas, se sobrescriben los archivos
  existentes con estos nombres.

## Instalación y ejecución

Desde una terminal situada en esta carpeta, con Python 3.13:

```powershell
python -m pip install -r requirements.txt matplotlib seaborn ipykernel
python -m streamlit run app_ventas_cyl.py
```

Para generar la imagen estática sin ejecutar el notebook:

```powershell
python dashboard_estatico_4d.py
```

Para ejecutar el notebook, ábrelo en VS Code con la extensión Jupyter y
selecciona el entorno Python donde instalaste las dependencias. Ejecuta las
celdas en orden, utilizando esta carpeta como directorio de trabajo.
