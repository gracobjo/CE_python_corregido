from sqlalchemy.orm import Session

from crear_bd_1N import motor, Departamento, Empleado

# 1:N Insertar datos
with Session(motor) as sesion:
    # Se insertan datos en ambas tablas
    depto_rh = Departamento(nombre="RRHH")
    depto_in = Departamento(nombre="Innovación")
    depto_ad = Departamento(nombre="Administración")

    Empleado(nombre="Ana García", departamento=depto_rh)
    Empleado(nombre="Luis Pérez", departamento=depto_rh)
    Empleado(nombre="Javier López", departamento=depto_rh)
    Empleado(nombre="Susana Martín", departamento=depto_rh)

    Empleado(nombre="Marta Rodríguez", departamento=depto_in)
    Empleado(nombre="Juan Martínez", departamento=depto_in)
    Empleado(nombre="Alfonso Mediavilla", departamento=depto_in)

    Empleado(nombre="Laura Sánchez", departamento=depto_ad)
    Empleado(nombre="Emilio Alonso", departamento=depto_ad)
    Empleado(nombre="Silvia Álvarez", departamento=depto_ad)

    # Los empleados se guardan por cascada al añadir sus departamentos
    sesion.add_all([depto_rh, depto_in, depto_ad])

    sesion.commit()
