print("Welcome to smart library.")
book_catalog={
        "book1":{"author":"author name","availability": True},
        "book2":{"author":"author name","availability": True},
}
borrowed_books={}
def view_all_books():
  print("Aavailable products")
  for book_title , details in book_catalog.items():
    author = details["author"]
    availability=details["availability"]
    print(f"Book title: | {book_title}  Author: | {author} Availability:| {availability}")

def borrow_book(book_title):
  print("Borrow books")
  if book_title in book_catalog:
    if book_catalog[book_title]["availability"]:
       book_catalog[book_title]["availability"]=False
       print("you have purchaed a book")
       borrowed_books[book_title]={"author":book_catalog[book_title]["author"]}
    else:
      print("sorry! the book is not currently available")
  else:
    print("Sorry the book is not available")


def return_book(book_title):
  print("Returned books")
  if book_title in book_catalog:
     if not book_catalog[book_title]["availability"]:
        book_catalog[book_title]["availability"]=True
        print("You have returned the book. Thank you.")
        del borrowed_books[book_title]
     else:
        print("The book is not available in our catalog.")
  else:
    print("You have not borrow a book from here.")
def adding_newbooks():
  print("adding new books")
  book_title=input("enter the title of the book you want to add. ")
  if book_title in book_catalog:
    print("book is already in catalog")
  else:
      author =input("enter the author of the book you are adding.")
      book_catalog[book_title]={"author":author,"availability":True}
      print(f"Book '{book_title}'by {author} added successfully!")
def view_borrowed_books():
  if borrowed_books:
    for book_title,info in borrowed_books.items():
      print(f"{book_title}  by {info['author']}")
  else:
      print("no book is borrowed")

def main_menu():
 while True:
  print("main menu")
  print("1.View books")
  print("2.Borrow book ")
  print("3.Return book")
  print("4.Add Books")
  print("5.View borrowed books")
  print("6.Exit.")
  choice=input("enter your choice.")
  if choice=="1":
   view_all_books()
  elif choice=="2":
    book_title=input("enter the title of book.  ")
    borrow_book(book_title)
    view_all_books()
  elif choice=="3":
   view_all_books()
   book_title=input("enter the title of the book you want to return.  ")
   return_book(book_title)
   view_all_books()
  elif choice=="4":
   adding_newbooks()
  elif choice=="5":
   view_borrowed_books()
  elif choice=='6':
    print("thanks for visiting.")
    break
  else:
    print("invalid choice! choose another one.")
main_menu()