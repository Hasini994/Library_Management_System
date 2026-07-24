class Book:
    def __init__(self,bookID,title,author,quantity):
        self.bookID=bookID
        self.title=title
        self.author=author
        self.quantity=quantity
    def display(self):
        print("bookID:",self.bookID)
        print("title:",self.title)
        print("author:",self.author)
        print("quantity:",self.quantity)
book1=Book(100,"python","galilio",4)
book2=Book(101,"science","astro",6)
book3=Book(102,"data science","chandra",8)
book4=Book(103,"algorithms","suji",10)
book1.display()
book2.display()
book3.display()
book4.display()
        