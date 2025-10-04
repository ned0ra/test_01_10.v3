from sqlalchemy import Column, ForeignKey, String
from sqlalchemy.dialects.mysql import INTEGER, TINYINT
from app.data.db import Base


class AssetExchangeContract(Base):

    __tablename__ = 'asset_exchange_contracts'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    exchange_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    asset_id = Column(INTEGER(unsigned=True), ForeignKey('assets.id'), nullable=False)
    contract = Column(String(128, collation='ascii_bin'), nullable=False)
    chain_id = Column(INTEGER(unsigned=True), ForeignKey('chains.id'), nullable=False)
