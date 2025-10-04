from sqlalchemy import Column, ForeignKey, DateTime, func
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT
from app.data.db import Base


class SignalStat(Base):
    __tablename__ = 'signal_stats'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    def __repr__(self):
        return f'<SignalStat(id={self.id})>'
