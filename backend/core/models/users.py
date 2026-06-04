import uuid
from sqlalchemy import (Column, String, Boolean, Date, DateTime, Text, Integer, func)
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID, VARCHAR, JSONB



class Users(Base):
    __tablename__="usuarios"

     # Identificação
    user_id        = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    nome_usuario   = Column(Text, nullable=False, unique=True)
    tipo_id       = Column(Integer, nullable=False)
    conta_id      = Column(VARCHAR(20), nullable=False)  # admin, gestor, vendedor

    
    def __repr__(self):
        return f"<User id={self.user_id} email={self.email} role={self.role}>"