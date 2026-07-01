from core.models.clientes import Clientes

from core.db import SessionLocal

import bcrypt
import os






def get_clients() -> list:
    """
    Function used to get all clients from the database.
    @return list of clients
    """
    database = SessionLocal()
    try:
        clientes = database.query(Clientes).all()
        client_list = [{"id": cliente.cliente_id, "nome": cliente.nome_cliente}     
                       for cliente in clientes]
        return client_list
    except Exception as e:
        print(f"Error getting clients: {e}")
        return []
    finally:
        database.close()