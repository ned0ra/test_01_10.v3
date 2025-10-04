from sqlalchemy import Column, ForeignKey, sql
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT, TINYINT, FLOAT, BOOLEAN
from app.data.db import Base
from app.models.main_model import MainModel
from app.models.exchange import ExchangeModel
from app.models.symbol import SymbolModel


class WatchingModel(MainModel):
    id: int
    amount: float
    symbol: SymbolModel
    ex_buy: ExchangeModel
    ex_sell: ExchangeModel
    spread: float
    is_spot: bool
    reversed: bool


class PushWatchingModel(MainModel):
    amount: float
    symbol: str
    ex_buy: str
    ex_sell: str
    spread: float
    is_spot: bool
    reversed: bool


class DeleteWatchingModel(MainModel):
    symbol: str
    ex_buy: str
    ex_sell: str
    is_spot: bool
    reversed: bool


class Watching(Base):
    __tablename__ = 'watching'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'), nullable=False)
    amount = Column(FLOAT, nullable=False)
    spread = Column(FLOAT, nullable=False)
    is_spot = Column(BOOLEAN, nullable=False, server_default=sql.true())
    reversed = Column(BOOLEAN, nullable=False)

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    ex_buy = relationship("Exchange", foreign_keys=[ex_buy_id], lazy="selectin")
    ex_sell = relationship("Exchange", foreign_keys=[ex_sell_id], lazy="selectin")
    user = relationship("User", foreign_keys=[user_id], lazy="selectin")

    def __repr__(self):
        return f'<Watching(id={self.id})>'
