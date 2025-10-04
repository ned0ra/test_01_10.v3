from sqlalchemy import Column, ForeignKey, DateTime, func, sql
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT, BOOLEAN
from sqlalchemy.ext.hybrid import hybrid_property
from app.data.db import Base
from app.models.main_model import MainModel
from app.models.exchange import ExchangeModel
from app.models.symbol import SymbolModel
from app.models.chain import ChainModel
from typing import List, Union, Dict, Optional
from datetime import datetime
from enum import Enum


class Alert(Base):
    __tablename__ = 'alerts'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    # spread = Column(FLOAT, nullable=False)
    price_buy = Column(FLOAT, nullable=False)
    is_double_checked = Column(BOOLEAN, default=False)
    hidden = Column(BOOLEAN, default=False, server_default=sql.false())
    price_sell = Column(FLOAT, nullable=False)
    volume = Column(FLOAT, nullable=False)
    price_be = Column(FLOAT)
    amount_be = Column(FLOAT)
    profit = Column(FLOAT)
    hidden_fee = Column(FLOAT, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())
    spot_fee_buy = Column(FLOAT, nullable=False)
    spot_fee_sell = Column(FLOAT, nullable=False)
    is_ctr_verified = Column(BOOLEAN, nullable=False)
    is_future_exists = Column(BOOLEAN, default=False, nullable=False)
    is_margin_exists = Column(BOOLEAN, default=False, nullable=False)

    chains = relationship("AlertChain", back_populates="alert", lazy="selectin")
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


class AlertSortingKey(str, Enum):
    profit = 'profit'
    user_profit = 'user_profit'
    volume = 'volume'
    created_at = 'created_at'
    spread = 'spread'
    id = 'id'
    updated_at = 'updated_at'


class FavoriteSymbol(MainModel):
    symbol: str
    ex_buy: str
    ex_sell: str


class FetchAlertsModel(MainModel):
    exs_buy: List[str] | None = None
    exs_sell: List[str] | None = None
    symbols: List[str] | None = None
    chains: List[str] | None = None
    hide_hidden_fee: bool | None = None
    profit: float | None = None
    user_profit: float | None = None
    volume: float | None = None
    spread_min: float | None = None
    page: int | None = 1
    sort_key: AlertSortingKey | None = None
    double_checked: bool = False
    amount_be: float | None = None
    favorite_symbols: List[FavoriteSymbol] | None = None


class AlertChainWithFee(MainModel):
    id: int
    chain: ChainModel
    fee_fix: float | None = None
    fee_percent: float | None = None
    fee_fix_usdt: float | None = None


class PushAlertChain(MainModel):
    chain: str
    fee_fix: float | None = None
    fee_percent: float | None = None
    fee_fix_usdt: float | None = None


class PushAlertModel(MainModel):
    symbol: str
    ex_buy: str
    ex_sell: str
    price_buy: float
    price_sell: float
    volume: float
    profit: Optional[float] = None
    chains: List[PushAlertChain]
    hidden_fee: float | None = None
    spot_fee_buy: float
    spot_fee_sell: float
    amount_be: float | None = None
    price_be: float | None = None
    is_double_checked: bool | None = None
    is_future_exists: bool = False
    is_margin_exists: bool = False
    is_ctr_verified: bool


class DeleteAlertModel(MainModel):
    symbol: str
    ex_buy: str
    ex_sell: str


class AlertModel(MainModel):
    id: int
    symbol: SymbolModel
    ex_buy: ExchangeModel
    ex_sell: ExchangeModel
    spread: float
    price_buy: float
    price_sell: float
    price_be: float | None = None
    volume: float
    profit: Optional[float] = None
    amount_be: float | None = None
    spot_fee_buy: float
    spot_fee_sell: float
    chains: List[AlertChainWithFee]
    hidden_fee: Union[float, None, bool] = None
    updated_at: datetime | None
    created_at: datetime | None
    duration: int
    user_profit: Optional[float] = None
    is_double_checked: bool | None = None
    is_future_exists: bool = False
    is_margin_exists: bool = False
    is_ctr_verified: bool

    
class FetchAlertByBunchModel(MainModel):
    alert: Optional[AlertModel]
    is_pro: bool
    pro: Optional[Dict]
