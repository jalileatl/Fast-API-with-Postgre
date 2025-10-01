from database import Base
from sqlalchemy import String, Boolean, Integer, Column, Text


class Item(Base):
    __tablename__ = 'items'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    price=Column(Integer, nullable=False)
    on_offer = Column(Boolean, default=False)

    def __ref__(self):
        
        return f"<Item name={self.name} price={self.price}>"

