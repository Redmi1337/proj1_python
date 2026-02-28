from fastapi import FastAPI, HTTPExeption
import uvicorn

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Biaach",
        "author": "Artem",
    },
    {   #как называется эта структура???
        "id": 2,
        "title": "Idk",
        "author": "Niggers",
    },
]

@app.get("/books")
def read_books():
    return books

@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPExeption(status_code=404, delail="Item not found")

if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)