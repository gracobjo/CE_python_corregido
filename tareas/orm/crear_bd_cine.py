import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, String, Integer, ForeignKey, URL
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

load_dotenv(Path(__file__).resolve().parent / ".env")

NOMBRE_BD = "cine"

url = URL.create(
    drivername="mysql+mysqlconnector",
    username=os.getenv("BIBLIOTECA_DB_USER"),
    password=os.getenv("BIBLIOTECA_DB_PASSWORD") or "",
    host=os.getenv("BIBLIOTECA_DB_HOST", "localhost"),
    port=int(os.getenv("BIBLIOTECA_DB_PORT", 3306)),
    database=NOMBRE_BD,
    query={"charset": "utf8mb4"},
)

motor = create_engine(url)


class Base(DeclarativeBase):
    pass


class Genero(Base):
    __tablename__ = "genero"

    id_genero: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column("NOMBRE", String(50), nullable=False, unique=True)

    peliculas: Mapped[list["Pelicula"]] = relationship(back_populates="genero")


class Pelicula(Base):
    __tablename__ = "peliculas"

    id_pelicula: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    titulo: Mapped[str] = mapped_column("TITULO", String(150), nullable=False)
    director: Mapped[str] = mapped_column("DIRECTOR", String(100), nullable=False)
    ano_creacion: Mapped[int] = mapped_column("ANO_CREACION", Integer, nullable=False)
    id_genero: Mapped[int | None] = mapped_column(ForeignKey("genero.id_genero"))
    duracion: Mapped[int] = mapped_column("DURACION", Integer, comment="Duración en minutos")

    genero: Mapped[Genero | None] = relationship(back_populates="peliculas")


if __name__ == "__main__":
    Genero.__table__.create(motor, checkfirst=True)
    print(f"Tabla 'genero' creada o ya existente en la base de datos '{NOMBRE_BD}'")
