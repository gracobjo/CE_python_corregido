from sqlalchemy import select, func
from sqlalchemy.orm import Session

from conexion import engine
from mapeo_tablas import Socio, Libro, Prestamo, Prorroga, Reserva


def ejecutar_pruebas_basicas() -> None:
    with Session(engine) as session:
        # 1. Primeros 5 libros del catálogo
        print("=" * 80)
        print("1. PRIMEROS 5 LIBROS DEL CATÁLOGO")
        print("=" * 80)
        libros = session.scalars(select(Libro).limit(5)).all()
        print(f"{'ID':<3} | {'TÍTULO':<35} | {'AUTOR':<25} | {'STOCK':<5}")
        print("-" * 80)
        for l in libros:
            print(f"{l.id_libro:<3} | {l.titulo:<35} | {l.autor:<25} | {l.ejemplares_disponibles:<5}")

        # 2. Préstamos retrasados con JOIN a Socio y Libro
        print("\n" + "=" * 80)
        print("2. PRÉSTAMOS RETRASADOS (JOIN SOCIO + LIBRO)")
        print("=" * 80)
        stmt_retrasados = (
            select(
                Prestamo.id_prestamo,
                Socio.nombre,
                Socio.apellidos,
                Libro.titulo,
                Prestamo.fecha_prestamo,
            )
            .join(Socio, Prestamo.id_socio == Socio.id_socio)
            .join(Libro, Prestamo.id_libro == Libro.id_libro)
            .where(Prestamo.estado == "retrasado")
            .order_by(Prestamo.fecha_prestamo)
        )
        print(f"{'ID':<4} | {'SOCIO':<28} | {'LIBRO':<30} | {'FECHA':<10}")
        print("-" * 80)
        for fila in session.execute(stmt_retrasados).all():
            socio_nombre = f"{fila.nombre} {fila.apellidos}"
            print(f"{fila.id_prestamo:<4} | {socio_nombre:<28} | {fila.titulo:<30} | {str(fila.fecha_prestamo):<10}")

        # 3. Conteo global de prórrogas y reservas
        print("\n" + "=" * 80)
        print("3. RESUMEN DE PRÓRROGAS Y RESERVAS")
        print("=" * 80)
        total_prorrogas = session.scalar(select(func.count(Prorroga.id_prestamo)))
        total_reservas = session.scalar(select(func.count(Reserva.id_reserva)))
        print(f"Total prórrogas: {total_prorrogas} | Total reservas: {total_reservas}")


if __name__ == "__main__":
    ejecutar_pruebas_basicas()