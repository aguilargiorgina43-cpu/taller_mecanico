from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from base_datos.conexion import SessionLocal
from servicio_schema import ClienteSchema
from logica_negocio.cliente_logica import obtener_clientes, crear_cliente

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/clientes")
def get_clientes(db: Session = Depends(get_db)):
    return obtener_clientes(db)

@router.post("/clientes")
def post_cliente(cliente: ClienteSchema, db: Session = Depends(get_db)):
    return crear_cliente(db, cliente)
