from sqlalchemy import Column, ForeignKey, DateTime, func
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT, BOOLEAN
from app.data.db import Base
from app.models.main_model import MainModel
from app.models.chain import ChainModel
from app.models.exchange import ExchangeModel
from app.models.symbol import SymbolModel
from datetime import datetime
from typing import List, Optional
from enum import Enum


class HunterSortKey(str, Enum):
    QvBuy = 'qv_buy'
    QvSell = 'qv_sell'
    QvRatio = 'qv_ratio'
    Signals = 'signals_count'
    LastSignalTs = 'last_signal_ts'


class RequestHunterAlertsModel(MainModel):
    exs_buy: Optional[List[str]] = None
    exs_sell: Optional[List[str]] = None
    # exs: Optional[List[str]] = None
    symbols: Optional[List[str]] = None
    page: Optional[int] = 0
    is_desc: bool = False
    sort_by: Optional[HunterSortKey] = None
    is_ctr_checked: bool = False
    hide_hidden_fee: bool = False
    qv_buy_from: Optional[float] = None
    qv_buy_to: Optional[float] = None
    qv_sell_from: Optional[float] = None
    qv_sell_to: Optional[float] = None
    qv_ratio_from: Optional[float] = None
    qv_ratio_to: Optional[float] = None


class HunterAlertModel(MainModel):
    id: int
    ex_buy: ExchangeModel
    ex_sell: ExchangeModel
    symbol: Optional[SymbolModel]
    spread: float
    hidden_fee: Optional[float]
    created_at: datetime
    spot_fee_buy: float
    spot_fee_sell: float
    is_ctr_checked: bool
    is_future_exists: bool
    is_margin_exists: bool
    qv_buy: Optional[float]
    qv_sell: Optional[float]
    qv_ratio: Optional[float]


class ResponseHunterAlertChainModel(MainModel):
    chain: ChainModel
    fee_fix: float
    fee_fix_usdt: float
    fee_percent: float


class ResponseHunterAlertModel(HunterAlertModel):
    signals_count: int
    last_signal_ts: Optional[datetime]
    chains: Optional[List[ResponseHunterAlertChainModel]]


class ResponseHunterAlertsModel(MainModel):
    alerts: List[ResponseHunterAlertModel]
    pages: int


class HunterAlert(Base):
    __tablename__ = 'hunter_alerts'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    spread = Column(FLOAT, nullable=False)
    hidden_fee = Column(FLOAT, nullable=True)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    spot_fee_buy = Column(FLOAT, nullable=False, default=0)
    spot_fee_sell = Column(FLOAT, nullable=False, default=0)
    qv_buy = Column(FLOAT, nullable=True)
    qv_sell = Column(FLOAT, nullable=True)
    qv_ratio = Column(FLOAT, nullable=True)

    signals_count = Column(SMALLINT(unsigned=True), nullable=False, default=0)
    last_signal_ts = Column(DateTime(timezone=True), nullable=True)

    is_ctr_checked = Column(BOOLEAN, nullable=False)
    is_future_exists = Column(BOOLEAN, default=False, nullable=False)
    is_margin_exists = Column(BOOLEAN, default=False, nullable=False)

    chains = relationship("HunterAlertChain", back_populates="alert", lazy="selectin")
    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    ex_buy = relationship("Exchange", foreign_keys=[ex_buy_id], lazy="selectin")
    ex_sell = relationship("Exchange", foreign_keys=[ex_sell_id], lazy="selectin")
