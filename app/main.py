from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.endpoints import authors, categories, books
app = FastAPI(
    title="Book Management API",
    description="An API for managing a collection of books.",
    version="1.0.0"
)
#include routers
app.include_router(authors.router, prefix="/authors", tags=["Authors"])
app.include_router(categories.router, prefix="/categories", tags=["Categories"])
app.include_router(books.router, prefix="/books", tags=["Books"])

@app.get("/")
def read_root():
    return {"message": "Book Management API is running111"}
