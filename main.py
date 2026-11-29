from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from database import Book, get_db

app = FastAPI(title="Personal Library API", description="API for managing a personal library")

class BookModel(BaseModel):
    title: str
    author: str
    year: int = Field(..., ge   =1800, le=2025)

@app.post("/books/", response_model=BookModel)
def create_book(book: BookModel, db: Session = Depends(get_db)):
    db_book = Book(title=book.title, author=book.author, year=book.year)
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

@app.get("/books/")
def get_books(db: Session = Depends(get_db), skip: int = 0, limit: int =5):
    return db.query(Book).offset(skip).limit(limit).all()

@app.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book

@app.put("/books/{book_id}", response_model=BookModel)
def update_book(book_id: int, book: BookModel, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    db_book.title = book.title
    db_book.author = book.author
    db_book.year = book.year
    db.commit()
    return db_book

@app.delete("/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if not db_book:
        raise HTTPException(status_code=404, detail="Book not found")
    db.delete(db_book)
    db.commit()
    return {"message": "Book deleted"}

@app.get("/books/author/{author}")
def get_author_books(author: str, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.author.ilike(f"%{author}%")). all()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found for this author")
    return book

@app.get("/books/year/{start_year}/{end_year}")
def get_books_year_range(start_year: int, end_year: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.year.between(start_year, end_year)).all()
    if not book:
        raise HTTPException(status_code=404, detail="Books not found between this range")
    return book

@app.get("/books/{book_id}/cover")
def upload_book_cover(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    file_path = "covers/" + str(book_id) + ".jpg"
    with open(file_path, "wb") as f:
        f.write(b"Real image data would be written here")
        book.cover_url = file_path

    return {"message": "Book cover uploaded", "cover_url": file_path}