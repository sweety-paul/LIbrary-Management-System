###-----------LIBRARY MANGEMENT SYSTEM -----------
class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        self.status = "Available"    #####--------  Because checking becomes easier.

    def show(self):
        print(self.title,":",self.author,":",self.status)
        print(repr(self.title))

class Library:
    def __init__(self):
        self.books = []

    def add_books(self,book_nm):
        found = self.search_book(book_nm.title)
        if found:
            print("Book already exists")
        else:
            self.books.append(book_nm)
    
    def show_books(self):
        if not self.books:
            print("No book in library")
            return
        
        for book_nm in self.books:
            book_nm.show()

    def search_book(self,book_nm):
        for book in self.books:
            if book_nm == book.title:
                return book
        return None
        
    def issue_book(self):
        book_nm = input("Enter book name:")
        book = self.search_book(book_nm)
        if book is None:
            print("Book not found")
            return
        
        if book.status == "Issued":
            print("Book already issued")
        else:
            book.status = "Issued"
            print("Book issued successfully")

    def return_book(self):
        book_nm = input("Enter book name:")
        book = self.search_book(book_nm)
        if book is None:
            print("Book not found")
            return
        if book.status == "Available":
            print("Book already in library")
        else:
            book.status = "Available"
            print("Book added to library successfully...")

    def save_file(self):
        with open("practicefile.txt","w") as f:
            for book in self.books:
                f.write(book.title + ":" + book.author + ":" + book.status +"\n")
            print("File saved successfully...")
    
    def load_file(self):
        try:
            with open("practicefile.txt","r") as f:
                for line in f:
                    line = line.strip()
                    title,author,status = line.split(":")
                    l_book = Book(title,author)
                    l_book.status = status
                    self.books.append(l_book)
        except FileNotFoundError:
            return
        
class Library_system:
    def __init__(self,book):
        self.book = book
    
    def menu(self,book):
        while True:
            print("MENU:---\n1.Show books\n2.Add book\n3.Search book\n4.Issue book\n5.Return book\n6.Save file\n7.Exit")

            try:
                choice = int(input("Enter choice:"))
            except ValueError:
                print("Invalid...")
                continue
                
            if choice == 1:
                book.show_books()
            
            elif choice == 2:
                title = input("Enter book name:")
                author = input("Enter author name:")
                book_nm = Book(title,author)
                book.add_books(book_nm)

            elif choice == 3:
                book_nm = input("Enter book name:")
                found = book.search_book(book_nm)
                if found:
                    found.show()
                else:
                    print("Book not found")
            
            elif choice == 4:
                book.issue_book()

            elif choice == 5:
                book.return_book()
            
            elif choice == 6:
                book.save_file()

            elif choice == 7:
                book.save_file()
                break

            else:
                print("Invalid input....")

book = Library()
book.load_file()
system = Library_system(book)
system.menu(book)