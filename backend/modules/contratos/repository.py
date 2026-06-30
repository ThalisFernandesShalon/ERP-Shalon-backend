import os

from core.db import SessionLocal
from core.models.contratos import Contratos

from datetime import datetime

from core.logger import LoggerInfos



def create_contrato(data: dict)-> dict:
    """
        function to create the contract, in the database, just create.
        

        @param data: dict ( with all contract data, includes the contract number and values monthly)

    """

    database = SessionLocal()

    try:
        contrato = Contratos(
            cliente_id=data.get("cliente"),
            numero_contrato=data.get("numero_contrato"),
            descricao=data.get("descricao", ""),
            data_inicio=data.get("data_inicio"),
            data_fim=data.get("data_fim"),
            status_contrato=data.get("status_contrato"),
            created_at=datetime.now(),
            updated_at=datetime.now(),
            objeto=data.get("objeto"),
            lei=data.get('lei'),
            ordem_servico=data.get("ordem_servico"),
            ta_vigente_inicio=data.get("ta_vigente_inicio"),
            ta_vigente_termino=data.get("ta_vigente_fim"),
            assinado=data.get("assinado"),
            valor_mensal=data.get("valor_mensal"),
            valor_anual=data.get("valor_anual"),
            apolice_seguro_garantia_numero=data.get("apolice_seguro_garantia_numero", ""),
            apolice_seguro_garantia_vigencia=data.get("apolice_seguro_garantia_vigencia", ""),
            cct_vigente=data.get("cct_vigente")
        )

        database.add(contrato)
        database.commit()
        database.refresh(contrato)

        return {'contrato_id': str(contrato.contrato_id)}

    except Exception as E:
        database.rollback()
        print(f"Error creating contract: {E}")
        return {'Error': str(E)}
    
