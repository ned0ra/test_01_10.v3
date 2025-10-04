from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, FLOAT
from app.data.db import Base
from app.models.main_model import MainModel
from app.models.alert import AlertModel
from app.models.chain import ChainModel


class AlertChain(Base):
    __tablename__ = 'alerts_chains'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    alert_id = Column(INTEGER(unsigned=True), ForeignKey('alerts.id'), nullable=False)
    chain_id = Column(INTEGER(unsigned=True), ForeignKey('chains.id'), nullable=False)
    fee_fix = Column(FLOAT)
    fee_fix_usdt = Column(FLOAT)
    fee_percent = Column(FLOAT)

    alert = relationship("Alert", foreign_keys=[alert_id], lazy="selectin")
    chain = relationship("Chain", foreign_keys=[chain_id], lazy="selectin")

    def __repr__(self):
        return f'<AlertChain(id={self.id}, chain_id={self.chain_id}, alert_id={self.alert_id})>'


class AlertChainModel(MainModel):
    id: int
    alert: AlertModel
    chain: ChainModel
    fee_fix: float | None
    fee_percent: float | None = None
    fee_fix_usdt: float | None = None
