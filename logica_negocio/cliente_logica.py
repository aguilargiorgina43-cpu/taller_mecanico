from sqlalchemy.orm import Session
from persistencia.cliente_modelo import Cliente

def obtener_clientes(db: Session):
    return db.query(Cliente).all()

def crear_cliente(db: Session, cliente):
    nuevo = Cliente(
        nombre=cliente.nombre,
        telefono=cliente.telefono,
        correo=cliente.correo
    )
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo
