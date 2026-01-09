import shlex
import sys

class Bookitems:
    """
    Represents individual book items in the library system.
    """
    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_borrowed = False
        self.borrowed_by = None

class Member:
    """
    Represents a member of the library system.
    """
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

class Librarysystem:
    """
    Represents the overall library management system.
    """
    def __init__(self):
        self.bookinventory = {}
        self.memberlist = {}
        self.book_id_gen = 1
        self.member_id_gen = 1

    # Add a new book to the library inventory
    def add_book(self, title, author, copies):
        num_copies = int(copies)
        book_id = self.book_id_gen
        self.bookinventory[book_id] = [Bookitems(title, author, book_id) for _ in range(num_copies)] 
        copy_text = "copies" if num_copies != 1 else "copy"      
        print(f'Book "{title}" by {author} added with book ID {book_id} ({num_copies} {copy_text})') #Book "1984" by George Orwell added with book ID 2 (2 copies)
        self.book_id_gen += 1

    # Register a new member in the library system
    def register_member(self, name):
        m_id = self.member_id_gen
        self.memberlist[m_id] = Member(name, m_id)
        member = self.memberlist[m_id]
        print(f'Member registered with member ID {m_id}: {name}') #Member registered with member ID 1: Alice Johnson
        self.member_id_gen += 1
    
    # Borrow a book for a member
    def borrow_book(self, m_id, b_id):
        m_id, b_id = int(m_id), int(b_id)
        member = self.memberlist.get(m_id)

        if not member:
            print(f'Member ID {m_id} not found')
            return

        book_copies = self.bookinventory.get(b_id)
        if not book_copies:
            print(f'Invalid Book ID {b_id}')
            return
        
        if len(member.borrowed_books) >= 3:
            print(f'Warning: Member {m_id} reached borrowing limit')
            return

        available_copies = next((b for b in book_copies if not b.is_borrowed), None)
        if not available_copies:
            print(f'Cannot borrow book: No Copies available')
        else:
            available_copies.is_borrowed = True
            member.borrowed_books.append(available_copies)
            print(f'Book "{available_copies.title}" borrowed by member ID {member.member_id}') #Book "The Great Gatsby" borrowed by member 1

    # Return a book from a member
    def return_book(self, m_id, b_id):
        m_id, b_id = int(m_id), int(b_id)
        member = self.memberlist.get(m_id)
        if not member:
            return
        returned_copies = next((b for b in member.borrowed_books if b.book_id == b_id), None)
        if returned_copies:
            returned_copies.is_borrowed = False
            member.borrowed_books.remove(returned_copies)
            print(f'Book "{returned_copies.title}" returned by member {member.member_id}') #Book "The Great Gatsby" returned by member 1
        else:
            print(f'Warning: Book {returned_copies.title} was not borrowed by member {m_id}')

    # Check availability of a book by its ID
    def check_availability(self, b_id):
        b_id = int(b_id)
        item_list = self.bookinventory.get(b_id)
        if not item_list:
            print (f'Warning: Book ID {b_id} not found in inventory')
            return

        copies_available = sum(1 for b in item_list if not b.is_borrowed)
        copy_text = "copies" if copies_available != 1 else "copy"
        print(f'Book ID {b_id} availability: {copies_available} {copy_text} available') #Book ID 1 availability: 1 copy available

    # Display all books borrowed by a member
    def display_member_books(self, m_id):
        m_id = int(m_id)
        member = self.memberlist.get(m_id)
        if member:
            books = [f'"{b.title}" (ID: {b.book_id})' for b in member.borrowed_books]
            books_str = ', '.join(books)
            print(f'Member {member.member_id} books: {books_str}') #Member 1 books: "The Great Gatsby" (ID: 1), "1984" (ID: 2)

    # Display overall library status
    def display_library_status(self):
        all_physical_books = [copy for copies in self.bookinventory.values() for copy in copies]
        total = len(all_physical_books)
        borrowed = sum(1 for b in all_physical_books if b.is_borrowed)
        print(f'Total Books:{total}')
        print(f'Total Borrowed:{borrowed}')
        print(f'Total Returned:{total - borrowed}')
        print(f'Library Status - Total books: {total}, Borrowed: {borrowed}, Available: {total - borrowed}') #Library Status - Total books: 3, Borrowed: 2, Available: 1
        
def main():
    # Used Input filename 'LMS_InputFile.txt'
    if len(sys.argv) < 2:
        print("Error: Please provide the Input filename")
        return

    lib = Librarysystem()
    try:
        with open("LMS_InputFile.txt", "r") as file:
            for line in file:
                if not line.strip():
                    continue
                parts = shlex.split(line)
                command = parts[0]
                args = parts[1:]
                if command == "add_book":
                    lib.add_book(*args)
                elif command == "register_member":
                    lib.register_member(*args)
                elif command == "borrow_book":
                    lib.borrow_book(*args)
                elif command == "return_book":
                    lib.return_book(*args)
                elif command == "check_availability":
                    lib.check_availability(*args)
                elif command == "display_member_books":
                    lib.display_member_books(*args)
                elif command == "display_library_status":
                    lib.display_library_status()
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()