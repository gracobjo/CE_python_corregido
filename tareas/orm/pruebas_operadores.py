from sqlalchemy import select
from sqlalchemy.orm import Session

from conexion import engine
from mapeo_tablas import Socio, Libro, Prestamo


def imprimir_libros(titulo_seccion: str, sentencia, session: Session) -> None:
    print(f"\n{'#' * 143}")
    print(f"# {titulo_seccion}")
    print(f"{'#' * 143}")
    print("SQL generado:")
    print(sentencia.compile(compile_kwargs={"literal_binds": True}))
    print()

    libros = session.scalars(sentencia).all()
    print(f"{'ID':<3} | {'ISBN':<20} | {'TÍTULO':<60} | {'AUTOR':<30} | {'AÑO':<4} | {'DISPONIBLES':<11}")
    print("=" * 143)
    for libro in libros:
        print(
            f"{libro.id_libro:<3} | "
            f"{libro.isbn:<20} | "
            f"{libro.titulo:<60} | "
            f"{libro.autor:<30} | "
            f"{libro.anio_publicacion:<4} | "
            f"{libro.ejemplares_disponibles:<11}"
        )


with Session(engine) as session:
    # 1. LIKE
    stmt_like = select(Libro).where(Libro.titulo.like("%la%")).order_by(Libro.titulo)
    imprimir_libros("1. OPERADOR LIKE (título contiene 'la')", stmt_like, session)

    # 2. BETWEEN
    stmt_between = (
        select(Libro)
        .where(Libro.anio_publicacion.between(2010, 2020))
        .order_by(Libro.anio_publicacion.asc())
    )
    imprimir_libros("2. OPERADOR BETWEEN (año entre 2010 y 2020)", stmt_between, session)

    # 3. IN
    stmt_in = select(Libro).where(Libro.id_libro.in_([1, 3, 5, 7])).order_by(Libro.id_libro)
    imprimir_libros("3. OPERADOR IN (id_libro en [1, 3, 5, 7])", stmt_in, session)

    # 4. NOT IN (lista de valores)
    stmt_not_in_lista = (
        select(Libro)
        .where(Libro.autor.not_in(["Elena Ferrante", "Alice Munro"]))
        .order_by(Libro.autor, Libro.titulo)
    )
    imprimir_libros("4. OPERADOR NOT IN (excluyendo Ferrante y Munro)", stmt_not_in_lista, session)

    # 5. NOT IN (subconsulta: libros nunca prestados)
    subq_prestados = select(Prestamo.id_libro).distinct()
    stmt_not_in_subq = (
        select(Libro)
        .where(Libro.id_libro.not_in(subq_prestados))
        .order_by(Libro.id_libro)
    )
    imprimir_libros("5. OPERADOR NOT IN CON SUBCONSULTA (nunca prestados)", stmt_not_in_subq, session)

    # 6. BETWEEN + IN aplicado a PRÉSTAMOS
    print(f"\n{'#' * 118}")
    print("# 6. PRÉSTAMOS ENTRE OCTUBRE Y NOVIEMBRE DE 2026 EN ESTADOS ('activo', 'retrasado')")
    print(f"{'#' * 118}")
    stmt_prestamos = (
        select(
            Prestamo.id_prestamo,
            Socio.nombre,
            Socio.apellidos,
            Libro.titulo,
            Prestamo.fecha_prestamo,
            Prestamo.estado,
        )
        .join(Socio, Prestamo.id_socio == Socio.id_socio)
        .join(Libro, Prestamo.id_libro == Libro.id_libro)
        .where(
            Prestamo.fecha_prestamo.between("2026-10-01", "2026-11-30"),
            Prestamo.estado.in_(["activo", "retrasado"]),
        )
        .order_by(Prestamo.fecha_prestamo)
    )
    print("SQL generado:")
    print(stmt_prestamos.compile(compile_kwargs={"literal_binds": True}))
    print()

    print(f"{'ID':<4} | {'SOCIO':<30} | {'LIBRO':<50} | {'FECHA':<12} | {'ESTADO':<10}")
    print("=" * 118)
    for p in session.execute(stmt_prestamos).all():
        nombre_completo = f"{p.nombre} {p.apellidos}"
        print(
            f"{p.id_prestamo:<4} | "
            f"{nombre_completo:<30} | "
            f"{p.titulo:<50} | "
            f"{str(p.fecha_prestamo):<12} | "
            f"{p.estado:<10}"
        )