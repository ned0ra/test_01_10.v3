from sqlalchemy import Column, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base
from datetime import datetime
from app.models.main_model import MainModel
from app.models.user import RefUserModel
from typing import List


class RefIncomeModel(MainModel):
    user: RefUserModel
    value: float
    created_at: datetime


class ResponseRefIncomesModel(MainModel):
    incomes: List[RefIncomeModel]
    pages: int


class RefAgentIncome(Base):
    __tablename__ = 'ref_agent_income'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ref_agent_id = Column(INTEGER(unsigned=True), ForeignKey('ref_agents.id'))
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'))
    value = Column(String(256), nullable=False)
    created_at = Column(DateTime, default=datetime.now())

    ref_agent = relationship("RefAgent", foreign_keys=[ref_agent_id], lazy="selectin")
    user = relationship("User", foreign_keys=[user_id], lazy="selectin")

    def __repr__(self):
        return f'<RefAgentIncome(id={self.id}, ref_agent_id={self.ref_agent_id}, value={self.value})>'
