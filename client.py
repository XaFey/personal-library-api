import typer
import requests
import json

app = typer.Typer()
API_URL = "http://127.0.0.1:8000"

@app.command()
def create_book(title: str, author: str, year: int):
    """Create a new book in the library."""
    response = requests.post(f"{API_URL}/books/", json={"title": title, "author": author, "year": year})
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def get_books(skip: int = 0, limit: int =5):
    """Retrieve all books in the library."""
    #Added limit and skip
    response = requests.get(f"{API_URL}/books/", params={"skip" : skip, "limit" : limit})
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def get_book(book_id: int):
    """Retrieve a book by ID."""
    response = requests.get(f"{API_URL}/books/{book_id}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def update_book(book_id: int, title: str, author: str, year: int):
    """Update a book by ID."""
    response = requests.put(f"{API_URL}/books/{book_id}", json={"title": title, "author": author, "year": year})
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def delete_book(book_id: int):
    """Delete a book by ID."""
    response = requests.delete(f"{API_URL}/books/{book_id}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def get_author_books(author: str):
    """Get books by author."""
    response = requests.get(f"{API_URL}/books/author/{author}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def get_books_year_range(start_year: int, end_year: int):
    """Get books between a range of years"""
    response = requests.get(f"{API_URL}/books/year/{start_year}/{end_year}")
    typer.echo(json.dumps(response.json(), indent=2))

@app.command()
def upload_book_cover(book_id: int):
    """Upload book cover."""
    response = requests.post(f"{API_URL}/books/{book_id}/cover")
    typer.echo(json.dumps(response.json(), indent=2))


if __name__ == "__main__":
    app()
