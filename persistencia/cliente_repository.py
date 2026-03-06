from sqlalchemy import text


def guardar_cliente_vehiculo(db, cliente, vehiculo):

    db.execute(
        text("INSERT INTO clientes(nombre, telefono) VALUES(:nombre,:telefono)"),
        {
            "nombre": cliente.nombre,
            "telefono": cliente.telefono
        }
    )

    db.commit()

    cliente_id = db.execute(text("SELECT LAST_INSERT_ID()")).scalar()

    db.execute(
        text("INSERT INTO vehiculos(placa, modelo, cliente_id) VALUES(:placa,:modelo,:cliente_id)"),
        {
            "placa": vehiculo.placa,
            "modelo": vehiculo.modelo,
            "cliente_id": cliente_id
        }
    )

    db.commit()
