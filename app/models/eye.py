from app.models.main_model import MainModel
from app.models.market_type import MarketTypeEnum
from app.data.db import Base
from sqlalchemy import Column, DateTime, ForeignKey, func, Float, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, TINYINT

from typing import Optional, List


class WarmupModel(MainModel):
    ex_buy: str
    ex_sell: str


class RequestClosePositionsModel(MainModel):
    ex_buy: str
    ex_sell: str
    asset: str
    market_type: MarketTypeEnum


class RequestCreateFuturesOrdersModel(MainModel):
    ex_buy: str
    ex_sell: str
    amount: float
    leverage: int
    slippage: Optional[float]
    price_buy: float
    price_sell: float
    asset: str
    notify_me: bool = False
    market_type: MarketTypeEnum
    close: Optional[bool] = False
    close_all: Optional[bool] = True
    reverse: Optional[bool] = False
    multi: Optional[List[int]] = None


class RequestPrepareApiModel(MainModel):
    ex_buy: str
    ex_sell: str
    leverage: int
    asset: str
    market_type: MarketTypeEnum


class RequestCreateFuturesOrderModel(MainModel):
    exchange: str
    amount: float
    max_amount: float
    leverage: int
    price: float
    asset: str
    notify_me: bool = False
    side: str
    close: bool = False


class RequestCreateSpotOrderModel(MainModel):
    exchange: str
    price: float
    amount: float
    asset: str
    side: str


class RequestBalanceModel(MainModel):
    exchange: str
    asset: str


class RequestDeleteTriggerInfoModel(MainModel):
    ex_buy: str
    ex_sell: str
    asset: str
    is_swap_buy: bool
    is_swap_sell: bool


class RequestSaveTriggerInfoModel(RequestDeleteTriggerInfoModel):
    trigger: float


class EyeTriggerInfo(Base):
    __tablename__ = 'eye_trigger'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'))
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    asset_id = Column(INTEGER(unsigned=True), ForeignKey('assets.id'), nullable=False)
    trigger = Column(Float, default=None)
    is_swap_buy = Column(Boolean, nullable=False)
    is_swap_sell = Column(Boolean, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    asset = relationship("Asset", foreign_keys=[asset_id], lazy="selectin")
    ex_buy = relationship("Exchange", foreign_keys=[ex_buy_id], lazy="selectin")
    ex_sell = relationship("Exchange", foreign_keys=[ex_sell_id], lazy="selectin")
    user = relationship("User", foreign_keys=[user_id], lazy="selectin")

    def __repr__(self):
        return f'<EyeTriggerInfo(user_id={self.user_id}, ex_buy_id={self.ex_buy_id}, ex_sell_id={self.ex_sell_id})>'
