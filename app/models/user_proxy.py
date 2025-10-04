from sqlalchemy import Column, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base


class UserProxy(Base):
    __tablename__ = "user_proxy"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    user_id = Column(INTEGER(unsigned=True), ForeignKey('users.id'), nullable=False)
    proxy_id = Column(INTEGER(unsigned=True), ForeignKey('proxies.id'), nullable=False)

    user = relationship("User", back_populates="proxy", foreign_keys=[user_id], lazy="selectin")
    proxy = relationship("Proxy", foreign_keys=[proxy_id], lazy="selectin")

    def __repr__(self):
        return f"<UserProxy(id={self.id}, user_id={self.user_id}, proxy_id={self.proxy_id})>"


    @hybrid_property
    def proxy_str(self):
        if self.proxy:
            return self.proxy.proxy_str
        return None
