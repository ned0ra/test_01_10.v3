from sqlalchemy import Column, ForeignKey, func, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT
from typing import Optional, List
from app.data.db import Base
from datetime import datetime
from app.models.main_model import MainModel
from app.models.exchange import ExchangeModel
from app.models.symbol import SymbolModel


class FetchVolumeAlertModel(MainModel):
    exchanges: Optional[List[str]] = None
    symbol: Optional[str] = None
    ratio: Optional[float] = None
    period: Optional[str] = None
    page: int = 0


class VolumeAlertModel(MainModel):
    exchange: ExchangeModel
    symbol: SymbolModel
    ratio: float
    before: float
    after: float
    created_at: datetime


class ResponseVolumeAlertsModel(MainModel):
    alerts: List[VolumeAlertModel]
    pages: int
    is_pro: bool


class VolumeAlert(Base):
    __tablename__ = 'volume_alerts'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    exchange_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    ratio = Column(FLOAT, nullable=False)
    before = Column(FLOAT, nullable=False)
    after = Column(FLOAT, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    exchange = relationship("Exchange", foreign_keys=[exchange_id], lazy="selectin")
