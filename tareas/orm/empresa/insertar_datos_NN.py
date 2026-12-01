from sqlalchemy.orm import Session

from crear_bd_NN import motor, Asignatura, Estudiante, Matricula

# N:N Insertar datos
with Session(motor) as sesion:
    mates = Asignatura(nombre="Matemáticas")
    fisica = Asignatura(nombre="Física")
    historia = Asignatura(nombre="Historia")

    ana = Estudiante(nombre="Ana García")
    luis = Estudiante(nombre="Luis Pérez")
    marta = Estudiante(nombre="Marta Rodríguez")
    juan = Estudiante(nombre="Juan Martínez")

    # Cada matrícula une un estudiante con una asignatura y guarda la nota
    Matricula(estudiante=ana, asignatura=mates, nota=8.5)
    Matricula(estudiante=ana, asignatura=fisica, nota=7.0)
    Matricula(estudiante=luis, asignatura=mates, nota=5.5)
    Matricula(estudiante=luis, asignatura=historia, nota=9.0)
    Matricula(estudiante=marta, asignatura=fisica, nota=6.5)
    Matricula(estudiante=marta, asignatura=historia, nota=8.0)
    Matricula(estudiante=juan, asignatura=mates, nota=4.5)
    Matricula(estudiante=juan, asignatura=fisica, nota=7.5)
    Matricula(estudiante=juan, asignatura=historia, nota=6.0)

    # Las matrículas se guardan por cascada al añadir asignaturas y estudiantes
    sesion.add_all([mates, fisica, historia, ana, luis, marta, juan])

    sesion.commit()
