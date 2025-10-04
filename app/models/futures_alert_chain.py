from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, FLOAT
from app.data.db import Base


class FuturesAlertChain(Base):
    __tablename__ = 'futures_alerts_chains'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    alert_id = Column(INTEGER(unsigned=True), ForeignKey('futures_alerts.id'), nullable=False)
    chain_id = Column(INTEGER(unsigned=True), ForeignKey('chains.id'), nullable=False)
    fee_fix = Column(FLOAT)
    fee_fix_usdt = Column(FLOAT)
    fee_percent = Column(FLOAT)

    alert = relationship("FuturesAlert", lazy="selectin")  # foreign_keys=[alert_id],
    chain = relationship("Chain", lazy="selectin")  # foreign_keys=[chain_id],

    def __repr__(self):
        return f'<FuturesAlertChain(id={self.id}, chain_id={self.chain_id}, alert_id={self.alert_id})>'


    __mapper_args__ = {
        'confirm_deleted_rows': False
    }
