from pydantic import BaseModel


class Cliente(BaseModel):
    nombre: str
    telefono: str


class Vehiculo(BaseModel):
    placa: str
    modelo: str


class ClienteVehiculo(BaseModel):
    cliente: Cliente
    vehiculo: Vehiculo
