from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.dialects.mysql import SMALLINT
from app.data.db import Base
from app.models.main_model import MainModel


class SymbolModel(MainModel):
    id: int
    name: str


class Symbol(Base):
    __tablename__ = 'symbols'

    id = Column(SMALLINT(unsigned=True), primary_key=True)
    name = Column(String(64), unique=True, nullable=False)
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    seen_at = Column(DateTime, nullable=False, server_default=func.now())

    def __repr__(self):
        return f'<Symbol(id={self.id}, name={self.name})>'
