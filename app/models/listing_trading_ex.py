from sqlalchemy import Column, DateTime, func, ForeignKey, INTEGER
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, TINYINT
from app.data.db import Base
from app.models import MainModel


class PushListingTradingEx(MainModel):
    exchange: str
    listing_id: int


class ListingTradingEx(Base):
    __tablename__ = "listings_exs"

    id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True)
    ex_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    listing_id = Column(INTEGER(unsigned=True), ForeignKey('listings.id'), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())

    listing = relationship("Listing", foreign_keys=[listing_id], lazy="selectin")
    exchange = relationship("Exchange", foreign_keys=[ex_id], lazy="selectin")
