from sqlalchemy import Column, DateTime, func, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import BIGINT, INTEGER
from sqlalchemy.ext.hybrid import hybrid_property
from app.data.db import Base


class DeferredTask(Base):
    __tablename__ = "deferred_tasks"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    chat_id = Column(BIGINT(unsigned=True), unique=True, nullable=False)
    access_type_id = Column(INTEGER(unsigned=True), ForeignKey('access_types.id'), default=None)

    access_type = relationship("AccessType", foreign_keys=[access_type_id], lazy="selectin")
    created_at = Column(DateTime(timezone=True), nullable=False, server_default=func.now())
    expires_at = Column(DateTime(timezone=True), server_default=None)

    def __repr__(self):
        return f"<DeferredTask(chat_id={self.chat_id}, id={self.id})>"


    @hybrid_property
    def access_type_str(self):
        if self.access_type:
            return self.access_type.name
        return 'spot_spot'
