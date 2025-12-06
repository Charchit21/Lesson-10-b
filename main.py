class Library:

    def __init__(self, Books, name):
        self.Books = Books
        self.name = name
        self.lent_books = {}

    def display_books(self):
        print(f"\nBooks available in {self.name}.")
        for book in self.Books:
            print(f" - {book}")

    def lend_book(self, user, book):
        if book not in self.Books:
            print(f"❌ Book not found in Library.")
        elif book in self.lent_books:
            print(f"❌ Book already lent to {self.lent_books[book]}.")
        else:
            self.lent_books[book] = user
            print(f"✅ Book Lent successfully to you.")
        
    def add_book(self, book):
        self.Books.append(book)
        print(f"✅ Book is added successfully")
    
    def return_book(self, book):
        if book in self.lent_books:
            del self.lent_books[book]
            print(f"✅ Books returned successsfully")
        else:
            print(f"❌ This book was not lent out.")

if __name__ == "__main__":
    library = Library(
        ["No Limits", "The Mocking Bird", "The Fine Print", "Terms and Conditions" , 
         "Namesake" , "The silent patient"],
         "Lets Upskill Library"
    )

    user = input("Enter your name: ")
    while True:
        print(f"\n1. Display Books\n2. Lend a Book\n3. Add a Book\n4. Return a Book\n5. Quit")
        choice = input("Enter Your Choice: ")

        if choice == '1':
            library.display_books()
        elif choice == '2':
            book = input("Enter the name of the book you want to lend: ")
            Library.lend_book(Library, user, book)
        elif choice == '3':
            book = input("Enter book to add: ")
            Library.add_book(Library, book)
        elif choice == '4':
            book = input("Enter book to return: ")
            Library.return_book(Library, book)
        elif choice == '5':
            print("👋, Goodbye!")
            break
        else:
            print("❌ Invalid Choice! Please try again.")