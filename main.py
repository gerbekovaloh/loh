
books = []

def add_book(title, author):
    books.append({"title": title, "author": author})
    print(f"Книга '{title}' добавлена.")

print("Добавьте книгу:")
add_book("Война и мир", "Толстой")
print("Книги в списке:", books)