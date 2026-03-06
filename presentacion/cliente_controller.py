from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from base_datos.conexion import SessionLocal
from servicio_schema import ClienteVehiculo
from logica_negocio.cliente_service import registrar_cliente_vehiculo

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/api/v1/taller/registrar-cliente-vehiculo")
def registrar(datos: ClienteVehiculo, db: Session = Depends(get_db)):
    return registrar_cliente_vehiculo(db, datos)
