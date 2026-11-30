from sqlalchemy import select, func
from sqlalchemy.orm import Session

from conexion import engine
from mapeo_tablas import Socio, Libro, Prestamo


def ejecutar_pruebas_agregaciones() -> None:
    with Session(engine) as session:
        # ---------------------------------------------------------------------
        # 1. Ejemplo exacto de la captura: Suma de ejemplares por autor con HAVING
        # ---------------------------------------------------------------------
        print("=" * 60)
        print("1. TOTAL DE EJEMPLARES DISPONIBLES POR AUTOR (HAVING > 5)")
        print("=" * 60)

        sentencia = (
            select(
                Libro.autor,
                func.sum(Libro.ejemplares_disponibles).label("total_libros"),
            )
            .group_by(Libro.autor)
            .having(func.sum(Libro.ejemplares_disponibles) > 5)
            .order_by(func.sum(Libro.ejemplares_disponibles).desc())
        )

        print("SQL generado:")
        print(sentencia.compile(compile_kwargs={"literal_binds": True}))
        print()

        libros = session.execute(sentencia).all()

        print(f"{'AUTOR':<30} | {'TOTAL EJEMPLARES':<16}")
        print("-" * 50)
        for libro in libros:
            print(f"{libro.autor:<30} | {libro.total_libros:<16}")

        # ---------------------------------------------------------------------
        # 2. Número de títulos distintos y media de ejemplares por autor
        # ---------------------------------------------------------------------
        print("\n" + "=" * 60)
        print("2. AUTORES CON MÁS DE UN TÍTULO EN EL CATÁLOGO")
        print("=" * 60)

        stmt_titulos = (
            select(
                Libro.autor,
                func.count(Libro.id_libro).label("num_titulos"),
                func.sum(Libro.ejemplares_disponibles).label("total_ejemplares"),
                func.round(func.avg(Libro.ejemplares_disponibles), 2).label("media_stock"),
            )
            .group_by(Libro.autor)
            .having(func.count(Libro.id_libro) > 1)
            .order_by(func.count(Libro.id_libro).desc())
        )

        print(f"{'AUTOR':<30} | {'TÍTULOS':<8} | {'STOCK TOTAL':<11} | {'MEDIA':<6}")
        print("-" * 65)
        for fila in session.execute(stmt_titulos).all():
            print(
                f"{fila.autor:<30} | "
                f"{fila.num_titulos:<8} | "
                f"{fila.total_ejemplares:<11} | "
                f"{fila.media_stock:<6}"
            )

        # ---------------------------------------------------------------------
        # 3. GROUP BY + HAVING con JOIN: Socios con más de 1 préstamo registrado
        # ---------------------------------------------------------------------
        print("\n" + "=" * 60)
        print("3. SOCIOS CON MÁS DE UN PRÉSTAMO EN EL HISTORIAL")
        print("=" * 60)

        stmt_socios_activos = (
            select(
                Socio.id_socio,
                Socio.nombre,
                Socio.apellidos,
                func.count(Prestamo.id_prestamo).label("total_prestamos"),
                func.min(Prestamo.fecha_prestamo).label("primer_prestamo"),
                func.max(Prestamo.fecha_prestamo).label("ultimo_prestamo"),
            )
            .join(Prestamo, Socio.id_socio == Prestamo.id_socio)
            .group_by(Socio.id_socio, Socio.nombre, Socio.apellidos)
            .having(func.count(Prestamo.id_prestamo) > 1)
            .order_by(func.count(Prestamo.id_prestamo).desc())
        )

        print(f"{'ID':<3} | {'SOCIO':<30} | {'PRÉSTAMOS':<9} | {'PRIMERO':<12} | {'ÚLTIMO':<12}")
        print("-" * 78)
        for s in session.execute(stmt_socios_activos).all():
            nombre_completo = f"{s.nombre} {s.apellidos}"
            print(
                f"{s.id_socio:<3} | "
                f"{nombre_completo:<30} | "
                f"{s.total_prestamos:<9} | "
                f"{str(s.primer_prestamo):<12} | "
                f"{str(s.ultimo_prestamo):<12}"
            )


if __name__ == "__main__":
    ejecutar_pruebas_agregaciones()