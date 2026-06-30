import uuid
from sqlalchemy import (Column, String, Boolean, Date, DateTime, Text, func, Numeric)
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID, VARCHAR, JSONB


class Contratos(Base):
    __tablename__="contratos"

    contrato_id      = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    cliente_id    = Column(UUID(as_uuid=True), foreign_key="clientes.cliente_id", default=uuid.uuid4)
    numero_contrato  = Column(Text, nullable=True)
    descricao      = Column(Text, nullable=True)
    data_inicio    = Column(Date(), nullable=True)
    data_fim         = Column(Date(), nullable=True)
    status_contrato    = Column(Text, nullable=False)
    created_at       = Column(Date(), server_default=func.now(), nullable=False)
    updated_at       = Column(Date(), server_default=func.now(),
                         onupdate=func.now(), nullable=False)
    objeto          =Column(Text, nullable=True)
    lei             = Column(Text, nullable=True)
    ordem_servico    = Column(String(50), nullable=True)
    ta_vigente_inicio = Column(Date(), nullable=True)
    ta_vigente_fim   = Column(Date(), nullable=True)
    assinado    = Column(Boolean, default=False, nullable=False)
    valor_mensal = Column(Numeric(15,2), nullable=True)
    valor_anual = Column(Numeric(15,2), nullable=True)
    apolice_seguro_garantia_numero = Column(Text, nullable=True)
    apolice_seguro_garantia_vigencia = Column(Text, nullable=True)
    cct_vigente = Column(Text, nullable=True)
    

    def __repr__(self):
        return f"<Contrato id={self.contrato_id} nome={self.nome_contrato}>"