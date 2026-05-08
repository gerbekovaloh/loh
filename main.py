
books = []

def add_book(title, author):
    if not title.strip() or not author.strip():
        print("Ошибка: название и автор не могут быть пустыми.")
        return
    books.append({"title": title.strip(), "author": author.strip()})
    print(f"Книга '{title}' добавлена.")

def list_books():
    if not books:
        print("Список книг пуст.")
        return
    for i, book in enumerate(books, 1):
        print(f"{i}. {book['title']} — {book['author']}")

def main():
    while True:
        print("\n=== Учёт книг ===")
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Выйти")
        choice = input("Ваш выбор: ")
        
        if choice == "1":
            title = input("Название: ")
            author = input("Автор: ")
            add_book(title, author)
        elif choice == "2":
            list_books()
        elif choice == "3":
            print("До свидания!")
            break
        else:
            print("Неверный ввод, попробуйте снова.")

if __name__ == "__main__":
    main()