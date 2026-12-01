from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from crear_bd_empresa import motor, Departamento

with Session(motor) as sesion:
    # Consulta por clave primaria
    depto = sesion.get(Departamento, 1)
    if depto:
        print(f"Id: {depto.id_departamento}")
        print(f"Departamento: {depto.nombre}")
        print(f"Jefe: {depto.jefe.nombre if depto.jefe else 'Sin jefe'}")

    # Todos los departamentos con su jefe
    print("\n--- Todos los departamentos ---")
    deptos = sesion.scalars(
        select(Departamento).options(selectinload(Departamento.jefe)).order_by(Departamento.id_departamento)
    ).all()
    for depto in deptos:
        print(f"Id: {depto.id_departamento}")
        print(f"Departamento: {depto.nombre}")
        print(f"Jefe: {depto.jefe.nombre if depto.jefe else 'Sin jefe'}")
        

