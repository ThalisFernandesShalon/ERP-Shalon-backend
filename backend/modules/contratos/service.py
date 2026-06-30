from modules.contratos import  repository as contrato_repository
import os 
from core.logger import logging





def create_contrato(contrato_data: dict) -> dict:
    """
    Function used to create a contrato in the database.
    @param contrato_data: dict
    @return dict with created contrato data
    """
    return contrato_repository.create_contrato(contrato_data)



