import uuid
from sqlalchemy import (Column, String, Boolean, DateTime, Text, func, ForeignKey)
from sqlalchemy.orm import relationship
from core.db import Base
from sqlalchemy.dialects.postgresql import UUID


class TrelloBoard(Base):
    __tablename__ = "trello_boards"

    board_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trello_board_id = Column(String(100), nullable=False, unique=True)
    name = Column(Text, nullable=False)
    url = Column(Text, nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),
                         onupdate=func.now(), nullable=False)

    lists = relationship("TrelloList", back_populates="board", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<TrelloBoard id={self.board_id} trello_id={self.trello_board_id} name={self.name}>"


class TrelloList(Base):
    __tablename__ = "trello_lists"

    list_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trello_list_id = Column(String(100), nullable=False, unique=True)
    name = Column(Text, nullable=False)
    board_id = Column(UUID(as_uuid=True), ForeignKey("trello_boards.board_id"), nullable=False)
    pos = Column(String(50), nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),
                         onupdate=func.now(), nullable=False)

    board = relationship("TrelloBoard", back_populates="lists")
    cards = relationship("TrelloCard", back_populates="list", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<TrelloList id={self.list_id} trello_id={self.trello_list_id} name={self.name}>"


class TrelloCard(Base):
    __tablename__ = "trello_cards"

    card_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    trello_card_id = Column(String(100), nullable=False, unique=True)
    name = Column(Text, nullable=False)
    description = Column(Text, nullable=True)
    list_id = Column(UUID(as_uuid=True), ForeignKey("trello_lists.list_id"), nullable=False)
    trello_list_id = Column(String(100), nullable=False)
    url = Column(Text, nullable=True)
    short_url = Column(Text, nullable=True)
    pos = Column(String(50), nullable=True)
    due_date = Column(DateTime(timezone=True), nullable=True)
    date_last_activity = Column(DateTime(timezone=True), nullable=True)
    ativo = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(),
                         onupdate=func.now(), nullable=False)

    list = relationship("TrelloList", back_populates="cards")

    def __repr__(self):
        return f"<TrelloCard id={self.card_id} trello_id={self.trello_card_id} name={self.name}>"
