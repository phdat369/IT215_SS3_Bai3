from fastapi import FastAPI
books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Clean Code",
        "author": "Lê Ánh Linh",
        "category": "programming",
        "year": 2008,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Computer Network",
        "author": "Vũ Hồng Vân",
        "category": "network",
        "year": 2019,
        "is_available": False
    }
]
app = FastAPI()
total_books = len(books) 
available_books = 0
borrowed_books = 0 
list_category = []
max_year = books[0]["year"]
for book in books:
    if book["is_available"] == True:
        available_books += 1
    elif book["is_available"] == False:
        borrowed_books += 1
    if book["category"] not in list_category:
        list_category.append(book["category"])
    if book["year"] > max_year:
        max_year = book["year"]
for book in books:
    if book["year"] == max_year:
        book_lates = book
@app.get("/books/statistics")
def get_books_statistics():
    return {
        "total_books":total_books,
        "available_books":available_books,
        "borrowed_books":borrowed_books
        }
@app.get("/books/categories")
def get_books_categories():
    return {"category": list_category}
@app.get("/books/latest")
def get_books_latest():
    if len(book_lates) == 0:
        return {"message":"No books availables"}
    return book_lates
