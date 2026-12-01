import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text, String, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, Session

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

NOMBRE_BD = "bd_1N"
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


class Departamento(Base):
    __tablename__ = "departamentos"

    id_departamento: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)

    empleados: Mapped[list["Empleado"]] = relationship(back_populates="departamento")


class Empleado(Base):
    __tablename__ = "empleados"

    id_empleado: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    id_departamento: Mapped[int | None] = mapped_column(ForeignKey("departamentos.id_departamento"))

    departamento: Mapped["Departamento | None"] = relationship(back_populates="empleados")


if __name__ == "__main__":
    Base.metadata.create_all(motor)
    print(f"Tablas creadas en la base de datos '{NOMBRE_BD}'")
