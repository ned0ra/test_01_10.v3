from sqlalchemy import Column, String
from sqlalchemy.dialects.mysql import INTEGER
from app.data.db import Base


class Asset(Base):

    __tablename__ = 'assets'

    id = Column(INTEGER(unsigned=True), primary_key=True)
    name = Column(String(16, collation='ascii_bin'), nullable=False)

    def __repr__(self):
        return f'{self.name} (#{self.id})'
