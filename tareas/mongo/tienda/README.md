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
