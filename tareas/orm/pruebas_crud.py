from datetime import date, timedelta
from sqlalchemy import select, update, delete
from sqlalchemy.orm import Session

from conexion import engine
from mapeo_tablas import Socio, Libro, Prestamo, Reserva


def ejecutar_pruebas_crud() -> None:
    # -------------------------------------------------------------------------
    # 1. INSERT (Alta de un socio y una reserva de prueba)
    # -------------------------------------------------------------------------
    with Session(engine) as session:
        nuevo_socio = Socio(
            nombre="Lucía",
            apellidos="Méndez Vega",
            email="lucia.mendez.test@example.com",
            telefono="600112233",
            fecha_alta=date.today(),
        )
        session.add(nuevo_socio)
        # flush() envía el INSERT a MySQL y rellena nuevo_socio.id_socio sin hacer commit aún
        session.flush()
        id_socio_creado = nuevo_socio.id_socio

        nueva_reserva = Reserva(
            id_libro=1,
            id_socio=id_socio_creado,
        )
        session.add(nueva_reserva)
        session.commit()
        id_reserva_creada = nueva_reserva.id_reserva

    print(f"[INSERT] Socio creado con ID={id_socio_creado} y Reserva ID={id_reserva_creada}")

    # -------------------------------------------------------------------------
    # 2. UPDATE (Modificación vía ORM y vía sentencia bulk update)
    # -------------------------------------------------------------------------
    with Session(engine) as session:
        # Forma A: Cargando el objeto en sesión y modificando atributos
        socio = session.get(Socio, id_socio_creado)
        if socio:
            socio.telefono = "699887766"

        # Forma B: UPDATE directo en SQL (ideal cuando no necesitas cargar el objeto)
        stmt_upd = (
            update(Socio)
            .where(Socio.id_socio == id_socio_creado)
            .values(email="lucia.mendez.actualizado@example.com")
        )
        session.execute(stmt_upd)
        session.commit()

        socio_actualizado = session.get(Socio, id_socio_creado)
        print(
            f"[UPDATE] Socio #{socio_actualizado.id_socio} -> "
            f"Tel: {socio_actualizado.telefono} | Email: {socio_actualizado.email}"
        )

    # -------------------------------------------------------------------------
    # 3. TRANSACCIÓN ATÓMICA (Préstamo + decremento de stock + rollback controlado)
    # -------------------------------------------------------------------------
    with Session(engine) as session:
        try:
            libro = session.get(Libro, 1)
            stock_inicial = libro.ejemplares_disponibles

            if stock_inicial <= 0:
                raise ValueError("Sin ejemplares disponibles para prestar")

            # Registramos el préstamo y descontamos 1 ejemplar en la misma transacción
            prestamo_prueba = Prestamo(
                id_socio=id_socio_creado,
                id_libro=libro.id_libro,
                fecha_prestamo=date.today(),
                fecha_devolucion_prevista=date.today() + timedelta(days=20),
                estado="activo",
            )
            libro.ejemplares_disponibles -= 1
            session.add(prestamo_prueba)
            session.flush()

            print(
                f"[TRANSACCIÓN] Préstamo #{prestamo_prueba.id_prestamo} preparado | "
                f"Stock libro #1: {stock_inicial} -> {libro.ejemplares_disponibles}"
            )

            # Forzamos un rollback intencionado para no alterar el stock real de tu catálogo
            raise RuntimeError("Rollback de demostración para mantener intacto el stock real")

        except Exception as e:
            session.rollback()
            libro_tras_rollback = session.get(Libro, 1)
            print(
                f"[ROLLBACK] Operación revertida ({e}). "
                f"Stock libro #1 restaurado a: {libro_tras_rollback.ejemplares_disponibles}"
            )

    # -------------------------------------------------------------------------
    # 4. DELETE (Limpieza de los registros de prueba creados en el paso 1)
    # -------------------------------------------------------------------------
    with Session(engine) as session:
        # Primero borramos la reserva (hija) para respetar la clave foránea hacia socios
        reserva = session.get(Reserva, id_reserva_creada)
        if reserva:
            session.delete(reserva)

        # Borrado directo mediante sentencia delete()
        session.execute(delete(Socio).where(Socio.id_socio == id_socio_creado))
        session.commit()

        comprobacion = session.scalar(
            select(Socio).where(Socio.id_socio == id_socio_creado)
        )
        print(f"[DELETE] Registros de prueba eliminados. ¿Existe socio #{id_socio_creado}?: {comprobacion}")


if __name__ == "__main__":
    ejecutar_pruebas_crud()