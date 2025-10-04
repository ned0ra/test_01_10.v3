from sqlalchemy import Column, ForeignKey, DateTime, Float
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base
from datetime import datetime
from app.models import MainModel
from typing import List


class RefAgentWithdrawalModel(MainModel):
    value: float
    deposit: float
    created_at: datetime


class ResponseRefWithdrawalsModel(MainModel):
    withdrawals: List[RefAgentWithdrawalModel]
    pages: int


class RefAgentWithdrawal(Base):
    __tablename__ = 'ref_agent_withdrawal'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ref_agent_id = Column(INTEGER(unsigned=True), ForeignKey('ref_agents.id'))
    value = Column(Float, nullable=False)
    deposit = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.now())

    ref_agent = relationship("RefAgent", foreign_keys=[ref_agent_id], lazy="selectin")

    def __repr__(self):
        return f'<RefAgentWithdrawal(id={self.id}, ref_agent_id={self.ref_agent_id}, value={self.value})>'
