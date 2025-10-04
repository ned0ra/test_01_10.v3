from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base
from app.models.main_model import MainModel
from datetime import datetime


class ProxyModel(MainModel):
    proxy_str: str


class Proxy(Base):

    __tablename__ = 'proxies'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    proxy_str = Column(String(256, collation='ascii_bin'), nullable=False)
    created_at = Column(DateTime(timezone=True), nullable=False, default=datetime.now(), server_default=func.now())

    user_proxies = relationship("UserProxy", back_populates="proxy", lazy="selectin")


    def __repr__(self):
        return f"<Proxy(id={self.id}, proxy_str={self.proxy_str})>"
