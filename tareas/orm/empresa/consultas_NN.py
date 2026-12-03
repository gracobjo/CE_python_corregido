from sqlalchemy import select, func
from sqlalchemy.orm import Session, selectinload

from crear_bd_NN import motor, Asignatura, Estudiante, Matricula

with Session(motor) as sesion:
    # Asignaturas de un alumno
    print("--- Asignaturas de un alumno (id 1) ---")
    alumno = sesion.get(Estudiante, 1)
    if alumno:
        print(f"Estudiante: {alumno.nombre}")
        for matricula in alumno.matriculas:
            print(f"  - {matricula.asignatura.nombre}")

    # Asignaturas de todos los alumnos
    print("\n--- Asignaturas de todos los alumnos ---")
    alumnos = sesion.scalars(
        select(Estudiante)
        .options(selectinload(Estudiante.matriculas).selectinload(Matricula.asignatura))
        .order_by(Estudiante.id_estudiante)
    ).all()
    for alumno in alumnos:
        asignaturas = ", ".join(m.asignatura.nombre for m in alumno.matriculas)
        print(f"{alumno.nombre}: {asignaturas}")

    # Notas de un alumno
    print("\n--- Notas de un alumno (id 1) ---")
    if alumno := sesion.get(Estudiante, 1):
        for matricula in alumno.matriculas:
            print(f"  {matricula.asignatura.nombre}: {matricula.nota}")

    # Número de asignaturas y notas de cada estudiante
    print("\n--- Número de asignaturas y notas de cada estudiante ---")
    alumnos = sesion.scalars(
        select(Estudiante)
        .options(selectinload(Estudiante.matriculas).selectinload(Matricula.asignatura))
        .order_by(Estudiante.id_estudiante)
    ).all()
    for alumno in alumnos:
        print(f"{alumno.nombre}: {len(alumno.matriculas)} asignaturas")
        for matricula in alumno.matriculas:
            print(f"  {matricula.asignatura.nombre}: {matricula.nota}")

    # Nota media de cada alumno
    print("\n--- Nota media de cada alumno ---")
    sentencia = (
        select(Estudiante.nombre, func.avg(Matricula.nota))
        .join(Matricula)
        .group_by(Estudiante.id_estudiante)
        .order_by(Estudiante.id_estudiante)
    )
    for nombre, media in sesion.execute(sentencia):
        print(f"{nombre}: {media:.2f}")

    # Alumno con la nota media más baja
    print("\n--- Alumno con la nota media más baja ---")
    sentencia = (
        select(Estudiante.nombre, func.avg(Matricula.nota))
        .join(Matricula)
        .group_by(Estudiante.id_estudiante)
        .having(func.avg(Matricula.nota).is_not(None))
        .order_by(func.avg(Matricula.nota), Estudiante.id_estudiante)
        .limit(1)
    )
    resultado = sesion.execute(sentencia).first()
    if resultado:
        nombre, media = resultado
        print(f"{nombre}: {media:.2f}")
    else:
        print("No hay alumnos con notas.")

    # Alumno con la nota media más alta
    print("\n--- Alumno con la nota media más alta ---")
    sentencia = (
        select(Estudiante.nombre, func.avg(Matricula.nota))
        .join(Matricula)
        .group_by(Estudiante.id_estudiante)
        .having(func.avg(Matricula.nota).is_not(None))
        .order_by(func.avg(Matricula.nota).desc(), Estudiante.id_estudiante)
        .limit(1)
    )
    resultado = sesion.execute(sentencia).first()
    if resultado:
        nombre, media = resultado
        print(f"{nombre}: {media:.2f}")
    else:
        print("No hay alumnos con notas.")

    # Nota media más alta mediante una subconsulta
    print("\n--- Nota media más alta (subconsulta) ---")
    medias = (
        select(
            Estudiante.id_estudiante,
            func.avg(Matricula.nota).label("media_alumno"),
        )
        .join(Matricula)
        .group_by(Estudiante.id_estudiante)
        .subquery()
    )
    sentencia = select(func.max(medias.c.media_alumno))
    media_maxima = sesion.scalar(sentencia)
    if media_maxima is not None:
        print(f"{media_maxima:.2f}")
    else:
        print("No hay alumnos con notas.")

    # Nota media de cada asignatura
    print("\n--- Nota media de cada asignatura ---")
    sentencia = (
        select(Asignatura.nombre, func.avg(Matricula.nota))
        .join(Matricula)
        .group_by(Asignatura.id_asignatura)
        .order_by(Asignatura.id_asignatura)
    )
    for nombre, media in sesion.execute(sentencia):
        print(f"{nombre}: {media:.2f}")

    # Asignatura con la nota media más alta
    print("\n--- Asignatura con la nota media más alta ---")
    sentencia = (
        select(Asignatura.nombre, func.avg(Matricula.nota))
        .join(Matricula)
        .group_by(Asignatura.id_asignatura)
        .having(func.avg(Matricula.nota).is_not(None))
        .order_by(func.avg(Matricula.nota).desc(), Asignatura.id_asignatura)
        .limit(1)
    )
    resultado = sesion.execute(sentencia).first()
    if resultado:
        nombre, media = resultado
        print(f"{nombre}: {media:.2f}")
    else:
        print("No hay asignaturas con notas.")

    # Estudiantes de cada asignatura con su nota
    print("\n--- Estudiantes de cada asignatura ---")
    asignaturas = sesion.scalars(
        select(Asignatura)
        .options(selectinload(Asignatura.matriculas).selectinload(Matricula.estudiante))
        .order_by(Asignatura.id_asignatura)
    ).all()
    for asignatura in asignaturas:
        print(f"{asignatura.nombre}:")
        for m in asignatura.matriculas:
            print(f"  - {m.estudiante.nombre}: {m.nota}")

    # Número de alumnos por asignatura
    print("\n--- Número de alumnos por asignatura ---")
    sentencia = (
        select(Asignatura.nombre, func.count(Matricula.id_matricula))
        .join(Matricula)
        .group_by(Asignatura.id_asignatura)
        .order_by(Asignatura.id_asignatura)
    )
    for nombre, total in sesion.execute(sentencia):
        print(f"{nombre}: {total}")

    # Alumnos que han aprobado todas sus asignaturas
    print("\n--- Alumnos que aprueban todas sus asignaturas ---")
    sentencia = (
        select(Estudiante.nombre)
        .join(Matricula)
        .group_by(Estudiante.id_estudiante)
        .having(
            func.count(Matricula.nota) == func.count(Matricula.id_matricula),
            func.min(Matricula.nota) >= 5,
        )
        .order_by(Estudiante.id_estudiante)
    )
    for nombre in sesion.scalars(sentencia):
        print(nombre)

    # Alumnos aprobados (nota >= 5) en Matemáticas
    print("\n--- Aprobados en Matemáticas ---")
    sentencia = (
        select(Estudiante.nombre, Matricula.nota)
        .join(Matricula)
        .join(Asignatura)
        .where(Asignatura.nombre == "Matemáticas", Matricula.nota >= 5)
    )
    for nombre, nota in sesion.execute(sentencia):
        print(f"{nombre}: {nota}")
