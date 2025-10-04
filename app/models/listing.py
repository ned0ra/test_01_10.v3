from sqlalchemy import Column, DateTime, func, ForeignKey, Boolean, sql
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT
from sqlalchemy.ext.hybrid import hybrid_property
from app.data.db import Base
from app.models import MainModel, SymbolModel, ExchangeModel

from datetime import datetime
from typing import Optional, List
from enum import Enum


class DateFilterType(str, Enum):
    today = 'today'
    tomorrow = 'tomorrow'
    all = 'all'
    yesterday = 'yesterday'


class RequestListingsModel(MainModel):
    symbol: Optional[str]
    exchanges: Optional[List[str]]
    date: Optional[DateFilterType]
    is_listed: Optional[bool]
    page: int = 0


class ListingModel(MainModel):
    start_at: datetime
    is_listed: bool
    created_at: datetime
    symbol: SymbolModel
    exchange: ExchangeModel
    exchanges: List[ExchangeModel]


class ResponseListingsModel(MainModel):
    listings: List[ListingModel]
    pages: int
    is_pro: bool


class Listing(Base):
    __tablename__ = "listings"

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    ex_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    start_at = Column(DateTime(timezone=True), nullable=False)
    is_listed = Column(Boolean, server_default=sql.false(), default=False, nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    exchange = relationship("Exchange", foreign_keys=[ex_id], lazy="selectin")
    listed_at = relationship("ListingTradingEx", back_populates="listing", lazy="selectin")


    @hybrid_property
    def exchanges(self):
        ls = [x.exchange for x in self.listed_at]
        return ls
