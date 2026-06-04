from flask import Blueprint, request, jsonify
from modules.clientes import service as client_service



##
#
# Routes from clients modules:
# This File should only contain the HTTP requests
# Doesnt put any logic, rules or anything else in this file
#
## 



bp = Blueprint('clientes', __name__)



@bp.get('/')
def get_Clients_request(limit: str | int='max')-> dict:
    ##
    # function to call clients from database
    # resi
    #
    #
    #
    ##
    

    return {}


@bp.get('/clientes/cnpj/<int:cnpj>')
def get_client_by_id(cnpj: str="") -> dict:
    ##
    # Funtion to get client data from cnpj
    # @param cnpj: should be a str with the cnpj infos, without .,/-
    # 
    #
    ##

    return {}


@bp.get('/clientes/name/<name>')
def get_clients_by_name(name: str) -> dict:
    ###

    return {}