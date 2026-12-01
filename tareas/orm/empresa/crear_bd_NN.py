import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, String, ForeignKey, Float, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

NOMBRE_BD = "bd_NN"
USUARIO = os.getenv("BIBLIOTECA_DB_USER")
PASSWORD = os.getenv("BIBLIOTECA_DB_PASSWORD") or ""
HOST = os.getenv("BIBLIOTECA_DB_HOST", "localhost")
PUERTO = int(os.getenv("BIBLIOTECA_DB_PORT", 3306))

# Se crea la base de datos
motor = create_engine(f"mysql+mysqlconnector://{USUARIO}:{PASSWORD}@{HOST}:{PUERTO}")

with Session(motor) as sesion:
    sesion.execute(text(f"CREATE DATABASE IF NOT EXISTS {NOMBRE_BD}"))
    sesion.commit()

motor = create_engine(
    f"mysql+mysqlconnector://{USUARIO}:{PASSWORD}@{HOST}:{PUERTO}/{NOMBRE_BD}", echo=False
)


class Base(DeclarativeBase):
    pass


class Asignatura(Base):
    __tablename__ = "asignaturas"

    id_asignatura: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)

    matriculas: Mapped[list["Matricula"]] = relationship(back_populates="asignatura", cascade="all, delete-orphan")


class Estudiante(Base):
    __tablename__ = "estudiantes"

    id_estudiante: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)

    matriculas: Mapped[list["Matricula"]] = relationship(back_populates="estudiante", cascade="all, delete-orphan")


class Matricula(Base):
    __tablename__ = "matricula"
    __table_args__ = (UniqueConstraint("id_asignatura", "id_estudiante"),)

    id_matricula: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nota: Mapped[float | None] = mapped_column(Float)
    id_asignatura: Mapped[int] = mapped_column(ForeignKey("asignaturas.id_asignatura"), nullable=False)
    id_estudiante: Mapped[int] = mapped_column(ForeignKey("estudiantes.id_estudiante"), nullable=False)

    asignatura: Mapped["Asignatura"] = relationship(back_populates="matriculas")
    estudiante: Mapped["Estudiante"] = relationship(back_populates="matriculas")


if __name__ == "__main__":
    Base.metadata.create_all(motor)
    print(f"Tablas creadas en la base de datos '{NOMBRE_BD}'")
