from sqlalchemy import Column, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT
from app.data.db import Base


class LatestFundingRate(Base):
    __tablename__ = "latest_funding_rates"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    exchange_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    current_rate = Column(FLOAT, nullable=False)
    next_ts = Column(DateTime, nullable=True)

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    exchange = relationship("Exchange", foreign_keys=[exchange_id], lazy="selectin")

    def __repr__(self):
        return (f'<LatestFundingRate(symbol={self.symbol}, '
                f'exchange={self.exchange}, '
                f'current_rate={self.current_rate})>')
