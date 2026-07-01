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
    #P
    ##

    try:
        clientes = client_service.get_clients()

        if clientes:
            
            return jsonify(clientes), 200
        else:  
            return jsonify({"message": "No clients found"}), 404
        
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500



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