from sqlalchemy import Column, String, Boolean
from sqlalchemy.dialects.mysql import TINYINT
from app.data.db import Base
from app.models.main_model import MainModel


class ExchangeModel(MainModel):
    id: int
    title: str
    name: str


class Exchange(Base):
    __tablename__ = 'exchanges'

    id = Column(TINYINT(unsigned=True), primary_key=True)
    title = Column(String(64), nullable=False)
    name = Column(String(64), unique=True, index=True, nullable=False)
    dex = Column(Boolean, nullable=False, default=0, server_default='0')

    def __repr__(self):
        # return f'<Exchange(title={self.title}, name={self.name})>'
        return f'{self.title} (#{self.id})'
