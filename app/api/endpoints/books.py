from fastapi import APIRouter, Depends, HTTPException, status, Query, UploadFile, File
from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import or_

from app. api.deps import get_db
from app import models
from app.schemas.book import Book, BookCreate, BookUpdate
from pathlib import Path
import uuid

router = APIRouter()

Cover_DIR = Path("app/static/covers")
Cover_DIR.mkdir(parents=True, exist_ok=True)

@router.get("/", response_model=List[Book])
def list_book(
    db: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    author_id: int | None = None,
    category_id: int | None = None,
    year: int | None = None,
    key_word: str | None = None
):
    #filter
    mb = models.Book
    query = db.query(mb)
    if author_id is not None:
        author_id = query.filter(mb.author_id == author_id)

    if category_id is not None:
        category_id = query.filter(mb.category_id == category_id)

    if year is not None:
        year = query.filter(mb.publised_year == year)
    if key_word is not None:
        like_pattern = f"%{key_word}%"
        query = query.filter(
            or_(
                mb.title.ilike(like_pattern),
                mb.description.ilike(like_pattern),
            )
        )
        books = query.offset(skip).limit(limit).all()
    return books

@router.get("/{book_id}", response_model=Book)
def get_book(
    book_id: int,
    db:Session = Depends(get_db),
):
    book = db.query(models.Book).filter(models.Book.id == book_id).first()
    if not book:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
             detail="Book not found",
        )
    return book

@router.post("/", response_model=Book, status_code=status.HTTP_201_CREATED)
def create_book(
    book_in: BookCreate,
    db: Session = Depends(get_db)
):
    author = db.query(models.Book).filter(models.Author.author == book_in.author_id).first()
    if not author:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Author not found",
        )
    
    category = db.query(models.Book).filter(models.Category.id == book_in.category_id).first()
