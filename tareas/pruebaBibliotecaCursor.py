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

try:
    # 1. fetchall: recupera todas las filas de golpe en una lista de tuplas
    with mysql.connector.connect(**config) as conexion:
        with conexion.cursor(buffered=True) as cursor:  #
            cursor.execute("SELECT id_libro, titulo, autor, anio_publicacion FROM libros WHERE anio_publicacion >= 2018")
            filas = cursor.fetchall()  #
            print(f"--- FETCHALL ({len(filas)} libros encontrados) ---")
            for fila in filas:  #
                print(fila)  #

    print("=" * 150)  #[cite: 4]

    # 2. fetchone: recupera las filas de una en una (avanza el puntero en cada llamada)
    with mysql.connector.connect(**config) as conexion:
        with conexion.cursor(buffered=True) as cursor:  #[cite: 4]
            cursor.execute("SELECT id_socio, nombre, apellidos, email FROM socios ORDER BY fecha_alta ASC")
            print("--- FETCHONE (primeros 3 socios) ---")
            for i in range(3):
                fila = cursor.fetchone()
                if fila:
                    print(f"Socio #{i+1}: {fila}")

    print("=" * 150)  #[cite: 4]

    # 3. fetchmany(size): recupera bloques/lotes de N filas cada vez
    with mysql.connector.connect(**config) as conexion:
        with conexion.cursor(buffered=True) as cursor:  #[cite: 4]
            cursor.execute("""
                SELECT p.id_prestamo, s.nombre, l.titulo, p.estado 
                FROM prestamos p
                JOIN socios s ON p.id_socio = s.id_socio
                JOIN libros l ON p.id_libro = l.id_libro
                ORDER BY p.id_prestamo ASC
            """)
            print("--- FETCHMANY (préstamos en lotes de 4) ---")
            lote = 1
            while True:
                filas = cursor.fetchmany(4)
                if not filas:
                    break
                print(f"Lote {lote}:")
                for fila in filas:
                    print("  ", fila)
                lote += 1

except Error as e:
    print(f"Error de MySQL: {e}")