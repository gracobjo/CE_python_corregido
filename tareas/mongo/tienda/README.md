# Conexión a MongoDB

Inicia MongoDB en `localhost:27017` y, desde la raíz del proyecto, ejecuta:

```powershell
python -m pip install -r tareas\mongo\tienda\requirements.txt
python tareas\mongo\tienda\conexion.py
```

El programa comprueba la conexión mediante `ping`. No crea bases de datos ni
colecciones. Si MongoDB no está disponible, muestra el error y termina con
código 1.

Para probar una primera consulta y listar las bases de datos disponibles:

```powershell
python tareas\mongo\tienda\listadoBD.py
```

Para acceder a `tienda` y listar sus colecciones:

```powershell
python tareas\mongo\tienda\accesoTienda.py
```

Para mostrar todos los documentos de cada colección de `tienda`:

```powershell
python tareas\mongo\tienda\productosTienda.py
```

Para consultar todos los documentos de la colección `pedidos`:

```powershell
python tareas\mongo\tienda\pedidosTienda.py
```

Para consultar todos los documentos de la colección `usuarios`:

```powershell
python tareas\mongo\tienda\usuariosTienda.py
```

Para probar consultas de productos por precio, orden, categoría y nombre, incluyendo
`find` y `find_one` por nombre exacto:

```powershell
python tareas\mongo\tienda\consultasProductos.py
```

Los valores de ejemplo son precio mínimo `50`, precio mayor que `100`, rango
inclusivo de `15` a `50`, precio exacto `15`, nombres que contienen `a`,
categoría `Monitores` y nombre exacto `Monitor 27 pulgadas 4K`; puedes
modificarlos en el archivo.
También se incluye una consulta con `$or` para la categoría `Periféricos`
o el precio exacto `299`.

Para practicar los operadores de comparación con `stock`, `categoria` y `precio`:

```powershell
python tareas\mongo\tienda\consultasComparacionProductos.py
```

Los ejemplos usan `$eq`, `$ne`, `$lt`, `$gt`, `$lte`, `$gte`, `$in` y
`$nin`, con valores que puedes modificar. MongoDB también incluye los
documentos sin el campo `stock` en los resultados de `$ne` y `$nin`.
Las consultas de categorías con `$ne` y `$nin` también incluyen documentos sin
`categoria`; la consulta de precios con `$gt` busca valores superiores a `300`.

Para practicar los operadores lógicos `$and`, `$or`, `$not` y `$nor`:

```powershell
python tareas\mongo\tienda\consultasLogicasProductos.py
```

Los ejemplos combinan condiciones de categoría, precio y stock. `$not` también
puede incluir documentos sin el campo consultado; `$nor` selecciona documentos
que no cumplen ninguna de sus condiciones, incluso si faltan campos.

Para practicar los operadores de elementos `$exists` y `$type`:

```powershell
python tareas\mongo\tienda\consultasElementosProductos.py
```

Los ejemplos comprueban si existe `stock` y buscan nombres de tipo cadena,
precios numéricos y valores nulos de stock. `$exists: true` incluye campos
con valor nulo, mientras que `$exists: false` busca campos ausentes. Para un
campo que es un array, `$type` también puede coincidir con sus elementos.

Para practicar los operadores de evaluación `$expr` y `$regex`:

```powershell
python tareas\mongo\tienda\consultasEvaluacionProductos.py
```

Los ejemplos comparan los valores de `precio` y `stock` de cada producto y
buscan patrones en su nombre sin distinguir mayúsculas de minúsculas. También
buscan categorías que empiezan por `P` y terminan en `s`, distinguiendo
mayúsculas de minúsculas. La comparación entre precio y stock es ilustrativa:
representan magnitudes distintas.
También se usan clases de caracteres: `[ABC]` busca cualquiera de las tres
letras, `[A-C]` expresa el mismo rango y `[0-9]` busca un dígito. El patrón
`^[^ABC]*$` busca valores completos sin ninguna de esas tres letras; los
ejemplos con letras usan `$options: "i"` para ignorar mayúsculas y minúsculas.

Para buscar usuarios cuyo correo cumpla un formato básico:

```powershell
python tareas\mongo\tienda\consultasEvaluacionUsuarios.py
```

La consulta supone que el correo está en el campo `email` de `usuarios`;
ajusta ese nombre si tu colección usa otro. La expresión es un ejemplo
simplificado: no admite todos los formatos válidos ni comprueba que la
dirección exista o pueda recibir mensajes.

Para filtrar nombres de productos con expresiones regulares:

```powershell
python tareas\mongo\tienda\consultasRegexProductos.py
```

Los ejemplos buscan al principio (`^`), en cualquier posición y al final
(`$`), sin distinguir mayúsculas de minúsculas. También combinan inicio y final
para encontrar nombres que empiezan por `D` y terminan en `B`.

Para consultar usuarios por nombre y fecha de registro, u ordenar por nombre:

```powershell
python tareas\mongo\tienda\consultasUsuarios.py
```

Para consultar pedidos por total y estado, u ordenar por fecha:

```powershell
python tareas\mongo\tienda\consultasPedidos.py
```

Los filtros de ejemplo se pueden modificar en cada archivo.

Para probar `aggregate()` con productos:

```powershell
python tareas\mongo\tienda\agregacionProductos.py
```

La tubería selecciona los productos de la categoría `Periféricos` con `$match`,
los ordena por precio descendente con `$sort` y usa `$project` para mostrar
únicamente el nombre y el precio, sin el campo `_id`. Una segunda tubería
agrupa todos los productos por categoría con `$group` y calcula el precio medio
con `$avg`, que ignora los
precios no numéricos. `$addFields` añade la media con el 21 % de IVA antes de
redondear ambas medias a dos decimales con `$round`; al ser números, pueden
mostrarse sin ceros finales. La etapa `$limit` está comentada: si se activa,
devuelve como máximo cinco categorías y, sin `$sort`, no se garantiza cuáles.
La categoría se muestra en el campo `_id`; si falta o es nula, se agrupa bajo
`_id: None`.

Al ejecutar el programa también se actualiza la colección `productos`:
`update_many` usa una tubería con `$set` para guardar `precio_con_iva` (21 %,
redondeado a dos decimales) en cada producto con precio numérico. Los demás
campos se conservan; los productos sin precio numérico se omiten. Si el campo
ya existe, se recalcula y se sobrescribe.

Para exportar productos de una categoría a un CSV:

```powershell
python tareas\mongo\tienda\exportarProductosAudio.py --categoria "Monitores" --stock 40-50 --salida productos_monitores.csv
```

El CSV contiene `nombre`, `precio`, `stock` y `categoria`. Se buscan nombres no
vacíos y la categoría exacta indicada, sin distinguir mayúsculas de minúsculas.
Si se omite `--categoria`, se usa `Audio`.

La opción `--precio` acepta números no negativos, enteros o decimales con punto:
`50` busca el valor exacto; `20-50` incluye ambos extremos; `20-` busca desde
20; y `--precio=-50` busca hasta 50. Para un límite superior hay que usar el
signo `=` porque el valor empieza por `-`. Sin `--precio` no se filtra por precio.

```powershell
python tareas\mongo\tienda\exportarProductosAudio.py --precio 20-50
```

La opción `--stock` selecciona un filtro: `30`, `40-50` (ambos incluidos),
`0-70` (ambos incluidos), `70` o `mas-70` (estrictamente mayor que 70). Por
defecto se usa `todos`, que combina los cinco filtros con `$or`. Como `0-70`
y `mas-70` cubren todos los valores numéricos de stock desde cero, los demás
filtros son redundantes en esa combinación. Si se omite `--salida`, el archivo
es `productos_audio.csv` para `Audio` y `productos.csv` para otras categorías.
El archivo de salida se sobrescribe si ya existe.
