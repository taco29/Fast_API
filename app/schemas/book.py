from pydantic import BaseModel
from datetime import datetime

from app.schemas.author import Author
from app.schemas.category import Category

class BookBase(BaseModel):
    name: str
    description : str 
    published_year: int 
    author_id: int
    category_id: int

class BookCreate(BookBase):
    pass 

class BookUpdate(BaseModel):
    name: str | None = None
    description : str | None = None
    published_year: int | None = None
    author_id: int | None = None
    category_id: int | None = None

class BookInDBBase(BookBase):
    id : int
    cover_img: str | None = None
    create_at : datetime 
    updated_at : datetime
    class Config:
        from_attributes = True

class Book(BookInDBBase):
    author: Author
    category: Category
