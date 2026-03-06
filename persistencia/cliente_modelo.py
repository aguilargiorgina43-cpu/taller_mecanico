from sqlalchemy import Column, Integer, String
from base_datos.conexion import Base

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    telefono = Column(String(20))
    correo = Column(String(100))
