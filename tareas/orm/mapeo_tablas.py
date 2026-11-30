from sqlalchemy import create_engine, ForeignKey, String, Integer, DateTime, Date, select, and_, or_, not_, func
from sqlalchemy.dialects.mysql import INTEGER
from sqlalchemy.orm import DeclarativeBase, Session, Mapped, mapped_column, relationship
from sqlalchemy.exc import MultipleResultsFound, NoResultFound

from sqlalchemy import create_engine, ForeignKey, String, Integer, DateTime, Date, Enum, select, and_, or_, not_, func

from sqlalchemy.dialects.mysql import INTEGER, TIMESTAMP

class Base(DeclarativeBase):
    pass

class Libro(Base):
    __tablename__ = "libros"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4", "mysql_collate": "utf8mb4_unicode_ci"}

    id_libro = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    isbn = mapped_column(String(20), nullable=False)
    titulo = mapped_column(String(200), nullable=False)
    autor = mapped_column(String(150), nullable=False)
    anio_publicacion = mapped_column(Integer, nullable=False)
    ejemplares_disponibles = mapped_column(Integer)

prestamos = relationship("Prestamo", back_populates="libro")
reservas = relationship("Reserva", back_populates="libro")

class Socio(Base):
    __tablename__ = "socios"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4", "mysql_collate": "utf8mb4_unicode_ci"}

    id_socio = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    nombre = mapped_column(String(100))
    apellidos = mapped_column(String(150))
    email = mapped_column(String(150))
    telefono = mapped_column(String(20))
    fecha_alta = mapped_column(Date)

prestamos = relationship("Prestamo", back_populates="socio")
reservas = relationship("Reserva", back_populates="socio")

class Prestamo(Base):
    __tablename__ = "prestamos"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4", "mysql_collate": "utf8mb4_unicode_ci"}

    id_prestamo = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    id_socio = mapped_column(INTEGER(unsigned=True), ForeignKey("socios.id_socio"), nullable=False)
    id_libro = mapped_column(INTEGER(unsigned=True), ForeignKey("libros.id_libro"), nullable=False)
    fecha_prestamo = mapped_column(Date)
    fecha_devolucion_prevista = mapped_column(Date)
    fecha_devolucion_real = mapped_column(Date)
    estado = mapped_column(Enum("activo", "devuelto", "retrasado", name="estado_prestamo"))

socio = relationship("Socio", back_populates="prestamos")
libro = relationship("Libro", back_populates="prestamos")
prorroga = relationship("Prorroga", back_populates="prestamo", uselist=False)


class Prorroga(Base):
    __tablename__ = "prorrogas"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4", "mysql_collate": "utf8mb4_unicode_ci"}

    id_prestamo = mapped_column(INTEGER(unsigned=True), ForeignKey("prestamos.id_prestamo"), primary_key=True)
    fecha_anterior = mapped_column(Date)
    fecha_nueva = mapped_column(Date)
    fecha_prorroga = mapped_column(TIMESTAMP)

prestamo = relationship("Prestamo", back_populates="prorroga")


class Reserva(Base):
    __tablename__ = "reservas"
    __table_args__ = {"mysql_engine": "InnoDB", "mysql_charset": "utf8mb4", "mysql_collate": "utf8mb4_unicode_ci"}

    id_reserva = mapped_column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    id_libro = mapped_column(INTEGER(unsigned=True), ForeignKey("libros.id_libro"), nullable=False)
    id_socio = mapped_column(INTEGER(unsigned=True), ForeignKey("socios.id_socio"), nullable=False)
    fecha_reserva = mapped_column(TIMESTAMP, server_default=func.now())    

socio = relationship("Socio", back_populates="reservas")
libro = relationship("Libro", back_populates="reservas")