import csv
import sys
from pathlib import Path

from sqlalchemy.orm import Session

from sqlalchemy import select

from crear_bd_cine import motor, Genero, Pelicula

# Se puede pasar otro CSV como argumento: python insertar_pelicula.py otro.csv
fichero = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "peliculas.csv"

with open(fichero, newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))

with Session(motor) as sesion:
    # Se reutilizan los géneros existentes y se crean los que falten
    generos = {g.nombre: g for g in sesion.scalars(select(Genero))}
    peliculas = []
    for fila in filas:
        nombre = fila["genero"].strip().capitalize()
        if nombre not in generos:
            generos[nombre] = Genero(nombre=nombre)
        peliculas.append(
            Pelicula(
                titulo=fila["titulo"],
                director=fila["director"],
                ano_creacion=int(fila["ano_creacion"]),
                genero=generos[nombre],
                duracion=int(fila["duracion"]),
            )
        )

    sesion.add_all(peliculas)
    sesion.commit()
    print(f"{len(peliculas)} películas insertadas desde {fichero.name} ({len(generos)} géneros)")
