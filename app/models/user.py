from sqlalchemy import Boolean, Column, String, DateTime, func, Unicode, ForeignKey, sql
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import BIGINT, INTEGER, TINYINT
from sqlalchemy.ext.hybrid import hybrid_property
from app.data.db import Base, DEFAULT_COLLATION
from app.models.main_model import MainModel
from app.models.user_settings import UserSettingsModel
from app.models.watching import WatchingModel
from datetime import datetime
from typing import List, Optional, Dict
from pydantic import Field


class SetUserTzModel(MainModel):
    tz: str = Field(min_length=5, max_length=6)


class UserAuthTgModel(MainModel):
    id: int
    chat_id: Optional[int] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    username: Optional[str] = None
    photo_url: Optional[str] = None
    auth_date: int
    hash: str
    invited_by: Optional[str] = None


class UserAccessShortModel(MainModel):
    date_from: datetime
    date_to: datetime


class UserModel(MainModel):
    id: int
    chat_id: Optional[int] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    username: Optional[str] = None
    photo_url: Optional[str] = None
    is_active: Optional[bool] = None
    is_demo: Optional[bool] = None
    is_in_channel: Optional[bool] = None
    created_at: Optional[datetime]
    settings: List[UserSettingsModel]
    settings_dict_str: dict
    monitorings: List[WatchingModel]
    tz_offset: str
    current_access_list: Dict[str, UserAccessShortModel]


class RefUserModel(MainModel):
    id: int
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    username: Optional[str] = None
    created_at: Optional[datetime]
    current_access_list: Dict[str, UserAccessShortModel]


class ResponseRefUsersModel(MainModel):
    users: List[RefUserModel]
    pages: int


class UserInfoModel(MainModel):
    user: UserModel
    settings: Dict


class SaveFiltersModel(MainModel):
    pass


class SaveUserModel(MainModel):
    amount_usdt: Optional[float] = Field(ge=200, le=5000)
    amount_usdt_futures: Optional[float] = Field(ge=200, le=5000)
    amount_usdt_spot_futures: Optional[float] = Field(ge=200, le=5000)
    enable_alerts_sf: Optional[bool] = None
    enable_alerts_ff: Optional[bool] = None


class FetchExpUserModel(MainModel):
    chat_ids: List[int]


class ExpUserModel(MainModel):
    chat_id: int
    expires_at: Optional[datetime] = None
    access_type_str: Optional[str] = 'spot_spot'


class User(Base):
    __tablename__ = "users"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    first_name = Column(Unicode(128, collation=DEFAULT_COLLATION))
    last_name = Column(Unicode(128, collation=DEFAULT_COLLATION))
    username = Column(Unicode(128, collation=DEFAULT_COLLATION))
    chat_id = Column(BIGINT(unsigned=True), unique=True, nullable=False)
    photo_url = Column(String(256))
    # amount_usdt = Column(Float, default=200)
    # is_active = Column(Boolean, default=True, nullable=False)
    # is_demo = Column(Boolean, default=False, nullable=False)
    is_banned = Column(Boolean, server_default=sql.false(), nullable=False)
    is_in_channel = Column(Boolean, server_default=sql.false(), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    tz_offset = Column(String(6, collation='ascii_bin'), nullable=False, default='+00:00')
    # expires_at = Column(DateTime(timezone=True), server_default=None)
    invited_by_id = Column(INTEGER(unsigned=True), ForeignKey('ref_agents.id'))
    profiles_num = Column(TINYINT(unsigned=True), default=1, server_default='1')

    reg_keys = relationship("RegKey", back_populates="user", lazy="selectin")
    ref_incomes = relationship("RefAgentIncome", back_populates="user", lazy="selectin")
    proxy = relationship("UserProxy", back_populates="user", lazy="selectin")
    accesses = relationship("UserAccess", back_populates="user", lazy="selectin")
    settings = relationship("UserSettings", back_populates="user", lazy="selectin")
    invited_by = relationship("RefAgent", foreign_keys=[invited_by_id], lazy="selectin")
    monitorings = relationship("Watching", back_populates="user", lazy="selectin")
    api_keys = relationship("ApiKey", back_populates="user", lazy="selectin")


    @hybrid_property
    def settings_dict(self) -> dict:
        results = {}
        for x in self.settings:
            results[x.key] = x.value
        return results


    @hybrid_property
    def settings_dict_str(self):
        ls = {x.name: v for x, v in self.settings_dict.items()}  # noqa
        return ls


    @hybrid_property
    def current_access_list(self) -> Dict[str, Dict[str, datetime]]:
        results = {}
        for x in self.accesses:
            if x.activated and x.date_from <= datetime.now() <= x.date_to:
                results[x.access_type_str] = {
                    'date_from': x.date_from,
                    'date_to': x.date_to
                }
        return results


    @hybrid_property
    def current_access_list_full(self) -> Dict[str, Dict[str, datetime]]:
        results = {}
        for x in self.accesses:
            if x.activated and x.date_from <= datetime.now() <= x.date_to:
                results[x.access_type_str] = {
                    'date_from': x.date_from,
                    'date_to': x.date_to,
                    'id': x.id
                }
        return results


    @hybrid_property
    def tz_hm(self) -> (int, int):
        if not self.tz_offset:
            return 0, 0
        hours, minutes = self.tz_offset.split(':')[:2]
        try:
            hours = int(hours)
            minutes = int(minutes)
            return hours, minutes
        except ValueError:
            return 0, 0


    def __repr__(self):
        # return f"<User(chat_id={self.chat_id}, id={self.id})>"
        return f"{self.chat_id} ({self.username} #{self.id})"
