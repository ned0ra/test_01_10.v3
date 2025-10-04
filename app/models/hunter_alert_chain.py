from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, FLOAT
from app.data.db import Base


class HunterAlertChain(Base):
    __tablename__ = 'hunter_alerts_chains'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    hunter_alert_id = Column(INTEGER(unsigned=True), ForeignKey('hunter_alerts.id'), nullable=False)
    chain_id = Column(INTEGER(unsigned=True), ForeignKey('chains.id'), nullable=False)
    fee_fix = Column(FLOAT)
    fee_fix_usdt = Column(FLOAT)
    fee_percent = Column(FLOAT)

    alert = relationship("HunterAlert", lazy="selectin")
    chain = relationship("Chain", lazy="selectin")

    def __repr__(self):
        return f'<HunterAlertChain(id={self.id}, chain_id={self.chain_id}, hunter_alert_id={self.hunter_alert_id})>'


    __mapper_args__ = {
        'confirm_deleted_rows': False
    }
