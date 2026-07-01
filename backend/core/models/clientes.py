import uuid
from sqlalchemy import (Column, String, Boolean, Date, DateTime, Text, func)
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID, VARCHAR, JSONB




class Clientes(Base):
    __tablename__="clientes"

     # Identificação
    cliente_id        = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome_cliente      = Column(Text, nullable=False)
    razao_social      = Column(Text, nullable=True)
    cnpj              = Column(VARCHAR(18), nullable=True, unique=True)
    email             = Column(Text, nullable=True)
    telefone          = Column(VARCHAR(20), nullable=True)

    # Fiscal / comercial
    pessoa_fisica         = Column(Boolean, default=False, nullable=False)
    bloquear_faturamento  = Column(Boolean, default=False, nullable=False)
    optante_simples_nacional = Column(Boolean, default=False, nullable=False)
    exterior              = Column(Boolean, default=False, nullable=False)
    enviar_anexos         = Column(Boolean, default=False, nullable=False)
    inscricao_estadual    = Column(Text, nullable=True)
    inscricao_municipal   = Column(Text, nullable=True)

    # Integração externa
    codigo_cliente_omie   = Column(Text, nullable=True)
    codigo_cliente_integracao    = Column(Text, nullable=True)

    # Endereço / localização
    ambito    = Column(VARCHAR(30), nullable=True)
    endereco  = Column(VARCHAR(100), nullable=True)

    # Vigência
    ta_inicio = Column(Date, nullable=True)
    ta_fim    = Column(Date, nullable=True)

    # Metadados
    tags        = Column(JSONB, nullable=True)
    ativo       = Column(Boolean, default=True, nullable=False)
    created_at  = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at  = Column(DateTime(timezone=True), server_default=func.now(),
                         onupdate=func.now(), nullable=False)
    

    def __repr__(self):
        return f"<Cliente id={self.cliente_id} nome={self.nome_cliente}>"