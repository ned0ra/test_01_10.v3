from sqlalchemy import Column, ForeignKey, DateTime, Boolean, sql
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import INTEGER
from ..data.db import Base
from datetime import datetime, timedelta


class UserAccess(Base):
    __tablename__ = "user_accesses"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'), nullable=False)
    access_type_id = Column(INTEGER(unsigned=True), ForeignKey('access_types.id'))
    activated = Column(Boolean, server_default=sql.true(), default=True, nullable=False)
    date_from = Column(DateTime, nullable=False, default=datetime.now())
    date_to = Column(DateTime, nullable=False, default=datetime.now() + timedelta(3*365/12))

    user = relationship("User", back_populates="accesses", foreign_keys=[user_id], lazy="selectin")
    access_type = relationship("AccessType", foreign_keys=[access_type_id], lazy="selectin")


    @hybrid_property
    def access_type_str(self):
        if self.access_type:
            return self.access_type.name
        return None


    def __repr__(self):
        return (f"<UserAccess(id={self.id}, user_id={self.user_id}, "
                f"access_type={self.access_type}, date_from={self.date_from}, date_to={self.date_to})>")
