from fastapi import FastAPI

app = FastAPI()

book_list = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Tran Van B",
        "category": "web",
        "year": 2021,
        "is_available": False
    }
]

@app.get("/books/available")
def check_available():
    list_available = []
    for book in book_list:
        if book["is_available"]:
            list_available.append(book)
    return list_available

@app.get("/books/borrowed")
def check_borrowed():
    list_borrowed = []
    for book in book_list:
        if book["is_available"] is False:
            list_borrowed.append(book)
    return list_borrowed