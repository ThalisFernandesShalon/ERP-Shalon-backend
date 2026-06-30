from flask import Blueprint, request, jsonify
from modules.contratos import service as contrato_service


"""
 Routes with contratos connections:
"""
bp = Blueprint('contratos', __name__)


@bp.post('/contrato')
def create_contrato() -> dict:
    """"
        Function to create a contrato in database
    """
    data = request.get_json()
    if data is None:
        return jsonify({"error": "No data provided"}), 400
    elif data is not dict:
        return jsonify({"error": "Data must be a dictionary"}), 400
    elif not all(key in data for key in ["numeroContrato", "clienteId", "lei", "valorMensal", "valorAnual",
                                          "cctVigente", "numeroApolice", "vinculoApolice"]):
        return jsonify({"error": "Missing required fields"}), 400
    else:
        try:
           contrato = contrato_service.create_contrato(data)

           if "error" in contrato:
               return jsonify({"error": contrato["error"]}), 400
           
           return jsonify({"message": "Contrato created successfully", "contrato": contrato}), 201                                                                              
        except Exception as E:
            return jsonify({"error": f" {str(E)}"}), 400
       



