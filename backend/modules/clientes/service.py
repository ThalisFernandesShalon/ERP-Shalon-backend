import os 

from modules.clientes import repository as client_repository
from core.logger import logging







def get_clients() -> list:
    """
    Function used to get all clients from the database.
    @return list of clients
    """
    return client_repository.get_clients()