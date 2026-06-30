import uuid
from sqlalchemy import (Column, String, Boolean, Date, DateTime, Text, func)
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID, VARCHAR, JSONB 


class Conta(Base):
    __tablename__="conta"

    conta_id      = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    login        = Column(Text, nullable=False, unique=True)
    email_recup  = Column(Text, nullable=True)
    email        = Column(Text, nullable=True)
    password      = Column(Text, nullable=False)
    ativo         = Column(Boolean, default=True, nullable=False)
    created_at    = Column(Date(), server_default=func.now(), nullable=False)
    updated_at    = Column(Date(), server_default=func.now(),
                         onupdate=func.now(), nullable=False)
    

    def __repr__(self):
        return f"<Conta id={self.conta_id} login={self.login}>"
    