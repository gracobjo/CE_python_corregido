from sqlalchemy import select, delete, func
from sqlalchemy.orm import Session

from crear_bd_NN import motor, Asignatura, Estudiante, Matricula


def contar(sesion):
    return {
        "estudiantes": sesion.scalar(select(func.count(Estudiante.id_estudiante))),
        "asignaturas": sesion.scalar(select(func.count(Asignatura.id_asignatura))),
        "matriculas": sesion.scalar(select(func.count(Matricula.id_matricula))),
    }


with Session(motor) as sesion:
    print("Inicial:", contar(sesion))

    # 1. Quitar a un alumno de una asignatura (se elimina solo la matrícula)
    sentencia = (
        select(Matricula)
        .join(Estudiante)
        .join(Asignatura)
        .where(Estudiante.nombre == "Luis Pérez", Asignatura.nombre == "Matemáticas")
    )
    for matricula in sesion.scalars(sentencia).all():
        sesion.delete(matricula)
    sesion.commit()
    print("1. Matrícula de Luis en Matemáticas eliminada:", contar(sesion))

    # 2. Eliminar un alumno (sus matrículas se eliminan por cascada)
    for alumno in sesion.scalars(select(Estudiante).where(Estudiante.id_estudiante == 4)).all():
        sesion.delete(alumno)
    sesion.commit()
    print("2. Estudiante 4 eliminado con sus matrículas:", contar(sesion))

    # 3. Eliminar una asignatura (sus matrículas se eliminan por cascada)
    for asignatura in sesion.scalars(select(Asignatura).where(Asignatura.nombre == "Historia")).all():
        sesion.delete(asignatura)
    sesion.commit()
    print("3. Asignatura Historia eliminada con sus matrículas:", contar(sesion))

    # 4. Eliminación masiva sin cargar objetos (no aplica cascadas del ORM)
    sesion.execute(delete(Matricula).where(Matricula.nota < 7))
    sesion.commit()
    print("4. Matrículas con nota < 7 eliminadas:", contar(sesion))
