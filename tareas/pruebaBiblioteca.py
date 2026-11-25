import mysql.connector
from mysql.connector import Error

config = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "1234",
    "database": "biblioteca",
    "charset": "utf8mb4"
}

try:
    with mysql.connector.connect(**config) as conn:
        if conn.is_connected():
            print(f"Conectado a MySQL Server v{conn.server_info}\n")

            # dictionary=True devuelve cada fila como un diccionario {columna: valor}
            with conn.cursor(dictionary=True) as cursor:
                # 1. Conteo rápido de tablas
                cursor.execute("SELECT COUNT(*) AS total FROM libros")
                print(f"Total de libros en catálogo: {cursor.fetchone()['total']}\n")

                # 2. Consulta JOIN sobre los préstamos retrasados
                query = """
                    SELECT 
                        p.id_prestamo,
                        CONCAT(s.nombre, ' ', s.apellidos) AS socio,
                        s.email,
                        l.titulo,
                        p.fecha_devolucion_prevista,
                        p.estado
                    FROM prestamos p
                    JOIN socios s ON p.id_socio = s.id_socio
                    JOIN libros l ON p.id_libro = l.id_libro
                    WHERE p.estado = %s
                    ORDER BY p.fecha_devolucion_prevista ASC
                """
                cursor.execute(query, ("retrasado",))
                retrasos = cursor.fetchall()

                print("Préstamos retrasados:")
                for fila in retrasos:
                    print(
                        f"  - [{fila['fecha_devolucion_prevista']}] "
                        f"{fila['titulo']} -> {fila['socio']} ({fila['email']})"
                    )

except Error as e:
    print(f"Error al conectar o consultar MySQL: {e}")