from persistencia.cliente_repository import guardar_cliente_vehiculo


def registrar_cliente_vehiculo(db, datos):

    guardar_cliente_vehiculo(
        db,
        datos.cliente,
        datos.vehiculo
    )

    return {"mensaje": "Cliente y vehículo registrados"}
