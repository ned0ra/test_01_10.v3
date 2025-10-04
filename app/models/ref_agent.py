from sqlalchemy import Column, String, Float
from sqlalchemy.dialects.mysql import INTEGER, TINYINT
from app.data.db import Base
from app.models.main_model import MainModel


class RefAgent(Base):
    __tablename__ = 'ref_agents'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    name = Column(String(64), nullable=False)
    title = Column(String(64), nullable=False)
    access_code = Column(String(64), nullable=False)
    payment_amount = Column(TINYINT(unsigned=True), default=20)
    deposit = Column(Float, nullable=False, default=0)

    def __repr__(self):
        return f'<RefAgent(id={self.id}, name={self.name})>'


class RefAgentModel(MainModel):
    id: int
    name: str
    title: str
    deposit: float
