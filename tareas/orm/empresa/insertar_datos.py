from sqlalchemy.orm import Session

from crear_bd_empresa import motor, Departamento, Jefe

# 1:1 Insertar datos
with Session(motor) as sesion:
    depto_rh = Departamento(nombre="RRHH")
    depto_in = Departamento(nombre="Innovación")
    depto_ad = Departamento(nombre="Administración")

    Jefe(nombre="Ana García", departamento=depto_rh)  # Error si no se han creado las relaciones
    Jefe(nombre="Luis Pérez", departamento=depto_in)  # Error si no se han creado las relaciones
    Jefe(nombre="Javier López", departamento=depto_ad)  # Error si no se han creado las relaciones
    #Jefe(nombre="Marcos Rodríguez", departamento=depto_ad)

    # Los jefes se guardan por cascada al añadir sus departamentos
    sesion.add_all([depto_rh, depto_in, depto_ad])

    sesion.commit()
