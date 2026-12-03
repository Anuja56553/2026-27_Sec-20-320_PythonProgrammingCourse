class Library:
    def __init__(self, book):
        self.book = book
        self.available = True

    def display(self):
        print("Book:", self.book)
        print("Available:", self.available)

    def borrow(self):
        if self.available:
            self.available = False
            print("Book Borrowed Successfully")
        else:
            print("Book Not Available")

    def return_book(self):
        self.available = True
        print("Book Returned Successfully")


b1 = Library("Python Programming")

b1.display()
b1.borrow()
b1.display()
b1.return_book()
b1.display()