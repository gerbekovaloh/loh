# Версия 4: функция list_books
books = []

def add_book(title, author):
    books.append({"title": title, "author": author})
    print(f"Книга '{title}' добавлена.")

def list_books():
    if not books:
        print("Список книг пуст.")
        return
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['title']} — {book['author']}")

# Тест
add_book("1984", "Оруэлл")
list_books()