from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.orm import relationship, synonym

from app.db.base import Base


class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True, index=True)
    # DB currently has column named `desc`; keep attribute name `desc` to match DB/schema
    desc = Column(Text, nullable=True)
    # Provide an alias `description` so application schemas and constructors can use that name
    description = synonym("desc")

    #Relationship 1-n with Book
    books = relationship("Book", back_populates="category")