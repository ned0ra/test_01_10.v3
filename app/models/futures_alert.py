from sqlalchemy import Column, DateTime, func, ForeignKey, sql
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT, VARCHAR, BOOLEAN
from sqlalchemy.ext.hybrid import hybrid_property
from app.data.db import Base
from app.models.chain import ChainModel
from app.models.exchange import ExchangeModel
from app.models.symbol import SymbolModel
from app.models.main_model import MainModel
from datetime import datetime
from typing import List, Optional
from enum import Enum


class FuturesAlertSortingKey(str, Enum):
    created_at = 'created_at'
    id = 'id'
    updated_at = 'updated_at'
    spread = 'spread'
    funding_spread = 'funding_spread'
    rate = 'rate'


class FuturesAlertSystemModel(MainModel):
    symbol: SymbolModel
    ex_buy: ExchangeModel
    ex_sell: ExchangeModel


class FetchFuturesAlertSystemModel(MainModel):
    exs_buy: Optional[List[str]] = None
    exs_sell: Optional[List[str]] = None
    is_spot: Optional[bool] = None


class FetchFuturesAlertModel(MainModel):
    exs_buy: Optional[List[str]] = None
    exs_sell: Optional[List[str]] = None
    symbols: Optional[List[str]] = None
    chains: Optional[List[str]] = None
    favorite_symbols: Optional[List[str]] = None
    hide_hidden_fee: Optional[bool] = None
    volume: Optional[float] = None
    page: Optional[int] = 1
    is_spot: bool = True
    sort_key: Optional[FuturesAlertSortingKey] = FuturesAlertSortingKey.id
    spread_min: Optional[float] = None
    funding_min: Optional[float] = None
    is_ctr_checked: bool = False
    exclude_selected_symbols: bool = False


class AlertChainWithFee(MainModel):
    id: int
    chain: ChainModel
    fee_fix: Optional[float] = None
    fee_percent: Optional[float] = None
    fee_fix_usdt: Optional[float] = None


class FuturesAlertModel(MainModel):
    id: int
    symbol: SymbolModel
    ex_buy: ExchangeModel
    ex_sell: ExchangeModel
    price_buy: float
    price_sell: float
    spread: float
    period: datetime | None
    rate: float | None = None

    period_long: datetime | None = None
    rate_long: float | None = None
    funding_spread: float | None = None

    volume: float
    max_volume: float
    fee_buy: float
    fee_sell: float
    spreads_buy: str
    spreads_sell: str
    updated_at: datetime
    created_at: datetime
    duration: int
    is_ctr_verified: bool
    is_spot: bool = True
    chains: List[AlertChainWithFee]
    is_listed_recently: bool = False


class FuturesAlertsModal(MainModel):
    alerts: List[FuturesAlertModel]
    pages: int
    user_amount: float


class DeleteFuturesAlertModel(MainModel):
    symbol: str
    ex_buy: str
    ex_sell: str


class PushFuturesAlertChain(MainModel):
    chain: str
    fee_fix: float | None = None
    fee_percent: float | None = None
    fee_fix_usdt: float | None = None


class PushFuturesAlertModel(MainModel):
    symbol: str
    ex_buy: str
    ex_sell: str
    price_buy: float
    price_sell: float
    volume: float
    chains: List[PushFuturesAlertChain]
    hidden_fee: float | None = None
    fee_buy: float
    fee_sell: float
    spreads_buy: str
    spreads_sell: str
    is_ctr_verified: bool
    is_spot: bool = True
    stars: int = 0
    priority: int = 0
    funding_buy: Optional[float] = None
    funding_sell: Optional[float] = None


class FuturesAlert(Base):
    __tablename__ = "futures_alerts"

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    price_buy = Column(FLOAT, nullable=False)
    price_sell = Column(FLOAT, nullable=False)
    volume = Column(FLOAT, nullable=False)
    hidden = Column(BOOLEAN, default=False, server_default=sql.false())
    hidden_fee = Column(FLOAT, nullable=True)
    spreads_buy = Column(VARCHAR(1024), nullable=False)
    spreads_sell = Column(VARCHAR(1024), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())
    fee_buy = Column(FLOAT, nullable=False)
    fee_sell = Column(FLOAT, nullable=False)
    is_ctr_verified = Column(BOOLEAN, nullable=False)
    is_spot = Column(BOOLEAN, nullable=False, server_default=sql.true())
    alerting = Column(BOOLEAN, nullable=False, server_default=sql.false())
    priority = Column(TINYINT(unsigned=True), default=0, nullable=False)
    stars = Column(TINYINT(unsigned=True), default=0, nullable=False)
    is_listed_recently = Column(BOOLEAN, nullable=False, server_default=sql.false())

    rate = Column(FLOAT)
    rate_long = Column(FLOAT)
    period = Column(DateTime(timezone=True), default=None, server_default=sql.null())
    period_long = Column(DateTime(timezone=True), default=None, server_default=sql.null())

    chains = relationship("FuturesAlertChain", back_populates="alert", lazy="selectin")
    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    ex_buy = relationship("Exchange", foreign_keys=[ex_buy_id], lazy="selectin")
    ex_sell = relationship("Exchange", foreign_keys=[ex_sell_id], lazy="selectin")

    @hybrid_property
    def duration(self):
        return int(datetime.now().timestamp() - self.created_at.timestamp())


    @hybrid_property
    def spread(self):
        try:
            return (1-self.price_buy/self.price_sell)*100
        except ZeroDivisionError:
            return 0


    def __repr__(self):
        return f'<Alert(symbol_id={self.symbol_id}, ex_buy_id={self.ex_buy_id}, ex_sell_id={self.ex_sell_id})>'


    __mapper_args__ = {
        'confirm_deleted_rows': False
    }
