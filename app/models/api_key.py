import json

from pydantic import Field
from sqlalchemy import Column, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, TINYINT
from app.data.db import Base, DEFAULT_COLLATION
from app.models.main_model import MainModel
from sqlalchemy.ext.hybrid import hybrid_property
from typing import Optional, List


class SaveApiKeyModel(MainModel):
    api_key: str = Field(min_length=8)
    secret: str = Field(min_length=8)
    passphrase: Optional[str]
    proxy: Optional[str] = None
    extra: Optional[dict]


class ApiKeyModel(MainModel):
    key: str
    secret: str
    extra: Optional[dict]
    exchange_name: str
    passphrase: Optional[str]
    proxy: Optional[str] = None
    num: int = 0


class ResponseApiKeysModel(MainModel):
    api_keys: List[ApiKeyModel]
    proxy: str
    profiles_num: int


class ApiKey(Base):

    __tablename__ = 'api_keys'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    key = Column(String(512, collation='ascii_bin'), nullable=False)
    secret = Column(String(512, collation='ascii_bin'), nullable=False)
    passphrase = Column(String(32, collation=DEFAULT_COLLATION))
    extra_json = Column(Text(collation=DEFAULT_COLLATION))
    # proxy_id = Column(INTEGER(unsigned=True), ForeignKey('proxies.id'))
    proxy = Column(String(200, collation="ascii_bin"))
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'), nullable=False)
    exchange_id = Column(TINYINT(unsigned=True), ForeignKey('exchanges.id'), nullable=False)
    num = Column(TINYINT(unsigned=True), default=0, server_default='0')

    exchange = relationship("Exchange", foreign_keys=[exchange_id], lazy="selectin")
    # proxy = relationship("Proxy", foreign_keys=[proxy_id], lazy="selectin")
    user = relationship("User", foreign_keys=[user_id], lazy="selectin")

    @hybrid_property
    def exchange_name(self):
        if self.exchange:
            return self.exchange.name
        return None


    # @hybrid_property
    # def proxy_str(self):
    #     if self.proxy:
    #         return self.proxy.proxy_str
    #     return None


    @hybrid_property
    def extra(self):
        if self.extra_json:
            return json.loads(self.extra_json)
        return None


    def __repr__(self):
        return f'<ApiKey(id={self.id}, key={self.key}, secret={self.secret}, passphrase={self.passphrase})>'
