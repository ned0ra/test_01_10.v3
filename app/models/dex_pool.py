from sqlalchemy import Column, String, ForeignKey, Boolean
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import TINYINT, INTEGER, SMALLINT
from app.data.db import Base
from app.models.main_model import MainModel
from typing import Optional


class DexPoolModel(MainModel):
    address: str
    symbol_name: str
    native_symbol_name: Optional[str] = None
    chain_name: str
    dex_name: str
    cex_name: str
    dex_decimals: Optional[int] = None
    cex_decimals: Optional[int] = None
    reversed: bool = False
    available: int = 1


class DexPool(Base):
    __tablename__ = 'dex_pools'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'), nullable=False)
    native_symbol_id = Column(SMALLINT(unsigned=True), ForeignKey('symbols.id'))
    address = Column(String(128, collation="ascii_bin"), nullable=False)
    chain_id = Column(INTEGER(unsigned=True), ForeignKey('chains.id'), nullable=False)
    available = Column(TINYINT(unsigned=True), nullable=False, default=1, server_default="1")
    reversed = Column(Boolean, nullable=True, default=False, server_default="0")
    dex_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'))
    cex_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'))

    priority = Column(TINYINT(unsigned=True), default=0, server_default="0", nullable=False)
    dex_decimals = Column(TINYINT(unsigned=True))
    dex_decimals_f = Column(TINYINT(unsigned=True))
    dex_decimals_a = Column(TINYINT(unsigned=True))
    dex_decimals_b = Column(TINYINT(unsigned=True))

    chain = relationship("Chain", lazy="selectin")
    symbol = relationship("Symbol", foreign_keys=[symbol_id], lazy="selectin")
    native_symbol = relationship("Symbol", foreign_keys=[native_symbol_id], lazy="selectin")
    dex = relationship("Exchange", foreign_keys=[dex_id], lazy="selectin")
    cex = relationship("Exchange", foreign_keys=[cex_id], lazy="selectin")


    def __repr__(self):
        return f'{self.address} {self.symbol_name} (#{self.id})'


    @hybrid_property
    def symbol_name(self):
        if self.symbol:
            return self.symbol.name
        return None


    @hybrid_property
    def native_symbol_name(self):
        if self.native_symbol:
            return self.native_symbol.name
        return None


    @hybrid_property
    def chain_name(self):
        if self.chain:
            return self.chain.name
        return None


    @hybrid_property
    def dex_name(self):
        if self.dex:
            return self.dex.name
        return None


    @hybrid_property
    def cex_name(self):
        if self.cex:
            return self.cex.name
        return None
