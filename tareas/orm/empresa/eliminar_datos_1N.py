from sqlalchemy import select
from sqlalchemy.orm import Session

from crear_bd_1N import motor, Departamento

# 1:N Eliminación
with Session(motor) as sesion:
    sentencia = select(Departamento).where(Departamento.id_departamento == 3)
    eliminados = sesion.scalars(sentencia).all()

    for eliminado in eliminados:
        sesion.delete(eliminado)

    sesion.commit()
