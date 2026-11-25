import csv

import mysql.connector
from mysql.connector import Error


equipo = "localhost"  #

# Recuerda ajustar user y password a los de tu instalación local (ej. user="root")
config = {
    "host": equipo,
    "user": "root",
    "password": "1234",
    "database": "biblioteca",
    "charset": "utf8mb4"  #
}

archivo_csv = "libros_filtrados.csv"

sql = """
    SELECT id_libro, isbn, titulo, autor, anio_publicacion, ejemplares_disponibles
    FROM libros
    WHERE autor LIKE %s AND anio_publicacion BETWEEN %s AND %s
    ORDER BY anio_publicacion, titulo
"""

# Patrón del autor y años inicial y final (ambos incluidos).
# Cambia "%" por, por ejemplo, "%García%" para buscar autores que lo contengan.
datos = ("%", 2000, 2025)

try:
    with mysql.connector.connect(**config) as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(sql, datos)
            with open(archivo_csv, "w", newline="", encoding="utf-8-sig") as archivo:
                escritor = csv.writer(archivo)
                escritor.writerow(cursor.column_names)
                cantidad = 0
                for fila in cursor:
                    escritor.writerow(fila)
                    cantidad += 1
    print(f"Se han exportado {cantidad} libros a {archivo_csv}.")
except (Error, OSError) as error:
    raise SystemExit(f"Error al consultar o exportar los libros: {error}") from error
