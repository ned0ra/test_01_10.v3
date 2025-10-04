from sqlalchemy import Column, String, Float
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base


class AccessType(Base):
    __tablename__ = "access_types"

    id = Column(INTEGER(unsigned=True), primary_key=True)
    name = Column(String(32, collation='ascii_bin'), unique=True)

    def __repr__(self):
        return f"<AccessType(id={self.id}, name={self.name}>"
