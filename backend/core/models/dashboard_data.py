import uuid
from sqlalchemy import (Column, Numeric, String, Boolean, Date, DateTime, Text, Integer, func)
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID, VARCHAR, JSONB


class DashboardData(Base):
    __tablename__ = "dashboard_data"


    id  = Column(Integer, primary_key=True, autoincrement=True)
    valor_liquido  = Column(Numeric, nullable=True)
    valor_bruto = Column(Numeric, nullable=True)
    ambito  = Column(String(255), nullable=True)
    uf = Column(String(255), nullable=True)
    data_recebimento = Column(Date, nullable=True)
    faturado = Column(String(30), nullable=True)
    status = Column(String(30), nullable=True)
    contrato_analit = Column(String(50), nullable=True)
    competencia = Column(String(10), nullable=True)
    cct = Column(String(50), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


    def __repr__(self):
        return f"<DashboardData id={self.id} valor_liquido={self.valor_liquido} valor_bruto={self.valor_bruto} ambito={self.ambito} uf={self.uf} data_recebimento={self.data_recebimento} faturado={self.faturado} status={self.status} contrato_analit={self.contrato_analit} competencia={self.competencia} cct={self.cct}>"
    

    