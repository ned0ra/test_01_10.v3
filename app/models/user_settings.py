import enum

from typing import List
from sqlalchemy import Column, Unicode, ForeignKey, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base, DEFAULT_COLLATION
from app.models.main_model import MainModel


class SettingKeyEnum(enum.Enum):
    amount_usdt_futures = 1
    amount_usdt_spot_futures = 2
    enable_alerts_sf = 3
    enable_alerts_ff = 4
    amount_usdt = 5

    spot_futures_filter_symbols = 15
    spot_futures_filter_exs_buy = 16
    spot_futures_filter_exs_sell = 17
    spot_futures_filter_hidden_fees = 18
    spot_futures_filter_spread_min = 23
    spot_futures_filter_funding_min = 29
    spot_futures_filter_is_ctr_checked = 25
    spot_futures_filter_exclude_symbols = 27

    futures_futures_filter_symbols = 19
    futures_futures_filter_exs_buy = 20
    futures_futures_filter_exs_sell = 21
    futures_futures_filter_hidden_fees = 22
    futures_futures_filter_spread_min = 24
    futures_futures_filter_funding_min = 30
    futures_futures_filter_is_ctr_checked = 26
    futures_futures_filter_exclude_symbols = 28


class FiltersModel(MainModel):

    spot_futures_filter_symbols: List[str] | None = None
    spot_futures_filter_exs_buy: List[str] | None = None
    spot_futures_filter_exs_sell: List[str] | None = None
    spot_futures_filter_hidden_fees: bool | None = None
    spot_futures_filter_spread_min: float | None = None
    spot_futures_filter_funding_min: float | None = None
    spot_futures_filter_is_ctr_checked: bool | None = None
    spot_futures_filter_exclude_symbols: bool | None = None

    futures_futures_filter_symbols: List[str] | None = None
    futures_futures_filter_exs_buy: List[str] | None = None
    futures_futures_filter_exs_sell: List[str] | None = None
    futures_futures_filter_hidden_fees: bool | None = None
    futures_futures_filter_spread_min: float | None = None
    futures_futures_filter_funding_min: float | None = None
    futures_futures_filter_is_ctr_checked: bool | None = None
    futures_futures_filter_exclude_symbols: bool | None = None


class UserSettingsModel(MainModel):
    id: int
    user_id: int
    key: SettingKeyEnum
    value: str


class UserSettings(Base):
    __tablename__ = "user_settings"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'), nullable=False)
    key = Column(Enum(SettingKeyEnum), nullable=False)
    value = Column(Unicode(1000, collation=DEFAULT_COLLATION), nullable=False)

    user = relationship("User", foreign_keys=[user_id], lazy="selectin")

    def __repr__(self):
        return f"<UserSettings(id={self.id}, user_id={self.user_id}, key={self.key}, value={self.value})>"
