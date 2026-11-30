from sqlalchemy import func, select
from sqlalchemy.orm import Session

from conexion import engine
from mapeo_tablas import Libro


def mostrar_anio_con_mas_libros() -> None:
    with Session(engine) as sesion:
        sentencia = (
            select(
                Libro.anio_publicacion,
                func.count(Libro.id_libro).label("total_libros"),
            )
            .group_by(Libro.anio_publicacion)
            .order_by(func.count(Libro.id_libro).desc(), Libro.anio_publicacion.asc())
        )

        resultados = sesion.execute(sentencia).all()
        print(sentencia.compile(compile_kwargs={"literal_binds": True}))

        if not resultados:
            print("No hay libros registrados.")
            return

        maximo = resultados[0].total_libros
        print(f"Año(s) con más libros publicados ({maximo}):")
        for resultado in resultados:
            if resultado.total_libros != maximo:
                break
            print(f"- {resultado.anio_publicacion}")


if __name__ == "__main__":
    mostrar_anio_con_mas_libros()
