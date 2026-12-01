import argparse

from sqlalchemy.orm import Session

from crear_bd_cine import motor, Pelicula


def main() -> int:
    parser = argparse.ArgumentParser(description="Elimina una película por su identificador.")
    parser.add_argument("id_pelicula", type=int, help="Identificador de la película que se eliminará")
    args = parser.parse_args()

    if args.id_pelicula <= 0:
        parser.error("id_pelicula debe ser un entero positivo")

    with Session(motor) as sesion:
        pelicula = sesion.get(Pelicula, args.id_pelicula)
        if pelicula is None:
            print(f"No existe ninguna película con id {args.id_pelicula}.")
            return 1

        titulo = pelicula.titulo
        sesion.delete(pelicula)
        sesion.commit()

    print(f"Película eliminada: {titulo} (id {args.id_pelicula}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
