from sqlalchemy import Column, ForeignKey, String, DateTime, func, Float
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER, SMALLINT
from sqlalchemy.ext.hybrid import hybrid_property
from app.data.db import Base
from app.models.user import RefUserModel
from app.models.main_model import MainModel
from typing import List, Optional
from datetime import datetime
from pydantic import Field


class PutRegKeyModel(MainModel):
    key: str = Field(min_length=8, max_length=32)


class RefKeyModel(MainModel):
    key: str
    user: Optional[RefUserModel]
    expiration_time: int
    activated_at: Optional[datetime]


class ResponseRefKeysModel(MainModel):
    keys: List[RefKeyModel]
    pages: int


class RegKey(Base):
    __tablename__ = 'reg_keys'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    key = Column(String(32, collation='ascii_bin'), nullable=False)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'))
    expiration_time = Column(SMALLINT, nullable=False)
    activated_at = Column(DateTime, default=None)
    access_type_id = Column(INTEGER(unsigned=True), ForeignKey('access_types.id'), nullable=False)
    created_at = Column(DateTime, default=datetime.now, server_default=func.now())
    ref_agent_id = Column(INTEGER(unsigned=True), ForeignKey('ref_agents.id'))
    cost = Column(Float)

    invited_by = relationship("RefAgent", foreign_keys=[ref_agent_id], lazy="selectin")
    user = relationship("User", back_populates="reg_keys", foreign_keys=[user_id], lazy="selectin")
    access_type = relationship("AccessType", foreign_keys=[access_type_id], lazy="selectin")

    def __repr__(self):
        return f'<RegKey(id={self.id}, key={self.key})>'


    @hybrid_property
    def access_type_str(self):
        if self.access_type:
            return self.access_type.name
        return None
