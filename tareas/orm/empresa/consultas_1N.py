from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from crear_bd_1N import motor, Departamento

# Consulta por clave primaria
with Session(motor) as sesion:
    depto = sesion.get(Departamento, 1)
    if depto:
        print(f"Id: {depto.id_departamento}")
        print(f"Departamento: {depto.nombre}")
        
        for empleado in depto.empleados:
            print(f"  - {empleado.id_empleado}: {empleado.nombre}")
    else:
        print("No existe el departamento")

    # Todos los empleados de todos los departamentos
    print("\n--- Todos los departamentos con sus empleados ---")
    deptos = sesion.scalars(
        select(Departamento).options(selectinload(Departamento.empleados)).order_by(Departamento.id_departamento)
    ).all()
    for depto in deptos:
        print(f"Departamento {depto.id_departamento}: {depto.nombre}")
        for empleado in depto.empleados:
            print(f"  - {empleado.id_empleado}: {empleado.nombre}")
