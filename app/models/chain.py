from sqlalchemy import Column, String
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base
from app.models.main_model import MainModel


class Chain(Base):
    __tablename__ = 'chains'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    chain_id = Column(INTEGER(unsigned=True))
    name = Column(String(32), nullable=False)
    title = Column(String(32), nullable=False)

    parents = relationship("AlertChain", back_populates="chain", lazy="selectin")

    def __repr__(self):
        return f'<Chain(id={self.id}, chain_id={self.chain_id}, name={self.name})>'


class ChainModel(MainModel):
    id: int
    chain_id: int | None
    name: str
    title: str
