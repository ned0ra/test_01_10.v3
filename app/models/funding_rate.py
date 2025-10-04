from sqlalchemy import Column, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT
from app.data.db import Base
from app.models import MainModel, SymbolModel, ExchangeModel
from datetime import datetime


class PushFundingRateModel(MainModel):
    symbol: str
    exchange: str
    current_rate: float | None
    next_rate: float | None
    next_ts: int | None


class FundingRateModel(MainModel):
    symbol: SymbolModel
    exchange: ExchangeModel
    current_rate: float | None
    next_rate: float | None
    next_ts: datetime | None


class FundingRate(Base):
    __tablename__ = "funding_rates"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    exchange_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    current_rate = Column(FLOAT, nullable=False)
    next_rate = Column(FLOAT, nullable=True)
    next_ts = Column(DateTime, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    exchange = relationship("Exchange", foreign_keys=[exchange_id], lazy="selectin")

    def __repr__(self):
        return (f'<FundingRate(symbol={self.symbol}, '
                f'exchange={self.exchange}, '
                f'current_rate={self.current_rate})>')
