from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from ..data.db import Base
from ..models.main_model import MainModel


class RefAgentUrl(Base):
    __tablename__ = 'ref_agent_urls'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    ref_agent_id = Column(INTEGER(unsigned=True), ForeignKey('ref_agents.id'))
    channel_link = Column(String(256), nullable=False)
    chat_id = Column(String(32), nullable=False)

    ref_agent = relationship("RefAgent", foreign_keys=[ref_agent_id], lazy="selectin")

    def __repr__(self):
        return f'<RefAgentUrl(id={self.id}, ref_agent_id={self.ref_agent_id}, channel_link={self.channel_link})>'


class RefAgentShortModel(MainModel):
    title: str


class RefAgentUrlModel(MainModel):
    channel_link: str
    ref_agent: RefAgentShortModel
