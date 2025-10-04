from sqlalchemy import Column, ForeignKey, DateTime, func, Float, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, TINYINT, SMALLINT
from app.data.db import Base


class UserTrade(Base):
    __tablename__ = "user_trades"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'), nullable=False)
    ex_buy_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    ex_sell_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    price_buy = Column(Float, nullable=False)
    price_sell = Column(Float, nullable=False)
    amount = Column(Float, nullable=False)
    close = Column(Boolean, nullable=False)
    profile_num = Column(TINYINT(unsigned=True), default=0, server_default='0')
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    ex_buy = relationship("Exchange", foreign_keys=[ex_buy_id], lazy="selectin")
    ex_sell = relationship("Exchange", foreign_keys=[ex_sell_id], lazy="selectin")
