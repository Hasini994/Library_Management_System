from book import Book

class Library:
    def __init__(self):
        self.books = [
            Book(bookID=100,title="python",author="galilio",quantity=4),
            Book(bookID=101,title="science",author="astro",quantity=6),
            Book(bookID=102,title="data science",author="chandra",quantity=8),
            Book(bookID=103,title="algorithms",author="suji",quantity=10)
        ]

    def add_book(self):
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        quantity = int(input("Enter Quantity: "))

        book = Book(book_id, title, author, quantity)
        self.books.append(book)
        print(self.books)
        print("Book added successfully.")

    def return_book(self):
        bookID = int(input("Enter Book ID: "))

        for book in self.books:
            if book.bookID == bookID:
                book.quantity += 1
                print(self.books)
                print("Book returned successfully.")
                return

        print("Book not found.")

    def issue_book(self):
        bookID= int(input("Enter BookID: "))

        for book in self.books:
            if book.bookID ==bookID:
                if book.quantity > 0:
                    book.quantity -= 1
                    print(self.books)
                    print("Book issued successfully.")
                else:
                    print("Book is out of stock.")
                return

        print("Book not found.")

    def delete_book(self):
        bookID=int( input("Enter BookID: "))

        for book in self.books:
            if book.bookID == bookID:
                self.books.remove(book)
                print(self.books)
                print("Book deleted successfully.")
                return

        print("Book not found.")

    def search_book(self):
        bookID = int(input("Enter Book ID: "))
        for book in self.books:
            if book.bookID==bookID:
                print("book found")
                print("bookID:",book.bookID)
                print("title:",book.title)
                print("author:",book.author)
                print("quantity:",book.quantity)        

    

library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Return Book")
    print("3. Issue Book")
    print("4. Delete Book")
    print("5. Search Book")
    print("6. Display All Books")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        library.add_book()
    elif choice == "2":
        library.return_book()
    elif choice == "3":
        library.issue_book()
    elif choice == "4":
        library.delete_book()
    elif choice == "5":
        library.search_book()
    else:
        print("Invalid choice")

        
    


        
