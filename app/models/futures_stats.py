from sqlalchemy import Column, DateTime, func, ForeignKey, Date
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT
from app.data.db import Base


class FuturesStats(Base):
    __tablename__ = "futures_stats"

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    volume_buy = Column(FLOAT, nullable=False)
    volume_sell = Column(FLOAT, nullable=False)

    signal_date = Column(Date(), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    ex_buy = relationship("Exchange", foreign_keys=[ex_buy_id], lazy="selectin")
    ex_sell = relationship("Exchange", foreign_keys=[ex_sell_id], lazy="selectin")
