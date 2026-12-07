from storage import load_books, save_books

#models.py লেখো (OOP + Core Python)
"এই ফাইলে আমরা Book ক্লাস বানাব। নিজে হাতে লেখো:"
class Book:
    def __init__(self, book_id, title, author, year, category):
        self.id = book_id
        self.title = title
        self.author = author
        self.year = year
        self.category = category

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "category": self.category
        }
    @staticmethod
    def from_dict(data):
        return Book(data["id"], data["title"], data["author"], data["year"], data["category"])

"""
কেন লিখলাম:
class আর __init__ হলো OOP-এর ভিত্তি। একটা বই মানে একটা Book অবজেক্ট, যার নিজের নাম, লেখক, সাল আছে।
to_dict অবজেক্টকে dictionary বানায়, কারণ JSON ফাইলে আর API-তে শুধু dictionary পাঠানো যায়।
from_dict উল্টোটা করে: ফাইল থেকে পড়া dictionary-কে আবার Book অবজেক্ট বানায়।
"""
#Library ক্লাস (OOP, Lambda, Comprehension, Stack)
class Library:
    def __init__(self):
        self.books = [Book.from_dict(d) for d in load_books()]
        self.undo_stack = []

    def _save(self):
        save_books([b.to_dict() for b in self.books])

    def _next_id(self):
        return max((b.id for b in self.books), default=0) + 1

    def add_book(self, title, author, year, category):
        book = Book(self._next_id(), title, author, int(year), category)
        self.books.append(book)
        self.undo_stack.append(("add", book.id))
        self._save()
        return book

    def delete_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                self.undo_stack.append(("delete", book))
                self._save()
                return True
            return False

    def search(self, query):
            query = query.lower()
            return [b for b in self.books
                    if query in b.title.lower() or query in b.author.lower()]

    def sort_books(self, books, key):
            return sorted(books, key=lambda b: getattr(b, key))

    def undo(self):
            if not self.undo_stack:
                return False
            action, data = self.undo_stack.pop()
            if action == "add":
                self.books = [b for b in self.books if b.id != data]
            else:
                self.books.append(data)
            self._save()
            return True

"""
Library Class – Complete Explanation Notes
1. __init__() – Constructor
- Constructor হলো এমন একটি Method, যা Class-এর Object তৈরি হলে Automatically Run হয়।
- load_books() দিয়ে JSON File থেকে সব বইয়ের Data Load করা হয়।
- Book.from_dict(d) প্রতিটি Dictionary-কে Book Object-এ Convert করে।
- self.books List-এর মধ্যে সব Book Object Store করা হয়।
- self.undo_stack-এর মধ্যে আগের Actions-গুলো Store রাখা হয়, যাতে Undo করা যায়।
2. _save() – Data Save
- Library-এর সব Book Object-কে Dictionary-তে Convert করা হয়।
- b.to_dict() প্রতিটি Book-এর Data Dictionary তৈরি করে।
- save_books() দিয়ে সেই Data JSON File-এ Save করা হয়।
3. _next_id() – Generate New ID
- Library-তে থাকা সব বইয়ের ID Check করা হয়।
- max() দিয়ে সবচেয়ে বড় ID বের করা হয়।
- default=0 মানে কোনো বই না থাকলে 0 ধরা হবে।
- +1 দিয়ে নতুন বইয়ের জন্য পরবর্তী Unique ID তৈরি করা হয়।
4. add_book() – Add New Book
- নতুন Book Object তৈরি করা হয়।
- _next_id() দিয়ে নতুন ID তৈরি করা হয়।
- int(year) দিয়ে Year-কে Integer-এ Convert করা হয়।
- append() দিয়ে নতুন Book-টি books List-এ যোগ করা হয়।
- Undo করার জন্য Add Action এবং Book ID Stack-এ রাখা হয়।
- _save() দিয়ে নতুন Book-এর Data JSON File-এ Save করা হয়।
- return book দিয়ে তৈরি হওয়া Book Object Return করা হয়।
5. delete_book() – Delete Book
- Library-এর প্রতিটি Book Check করা হয়।
- Book-এর ID এবং User-এর দেওয়া ID Match করছে কি না Check করা হয়।
- ID Match হলে সেই Book-টি List থেকে Remove করা হয়।
- Undo করার জন্য Delete Action এবং Book Object Stack-এ রাখা হয়।
- Updated Book List JSON File-এ Save করা হয়।
- Delete সফল হলে True Return করা হয়।
- কোনো Book-এর ID Match না করলে False Return করা হয়।
6. search() – Search Book
- Search Query-কে lower() দিয়ে ছোট হাতের অক্ষরে Convert করা হয়।
- এতে বড় হাতের ও ছোট হাতের অক্ষরের পার্থক্য থাকে না।
- List Comprehension ব্যবহার করে সব Book Search করা হয়।
- Title অথবা Author-এর মধ্যে Query থাকলে সেই Book Return করা হয়।
7. sort_books() – Sort Book
- sorted() দিয়ে Book List Sort করা হয়।
- key দিয়ে নির্ধারণ করা হয় কোন Attribute অনুযায়ী Sort হবে।
- lambda b দিয়ে প্রতিটি Book Object নেওয়া হয়।
- getattr(b, key) দিয়ে Book-এর নির্দিষ্ট Attribute-এর Value পাওয়া যায়।
- যেমন: key="title" দিলে Title অনুযায়ী Sort হবে।
8. undo() – Undo Previous Action
- Undo করার মতো কোনো Action Stack-এ আছে কি না Check করা হয়।
- কোনো Previous Action না থাকলে False Return করা হয়।
- undo_stack.pop() দিয়ে সর্বশেষ Action বের করা হয় এবং Stack থেকে Remove করা হয়।
- action-এ Action-এর নাম এবং data-তে সংশ্লিষ্ট ID বা Book থাকে।
- সর্বশেষ Action যদি Add হয়ে থাকে, তাহলে সেই Book Remove করা হয়।
- অন্যথায় Delete করা Book-টি আবার Library-তে Add করা হয়।
- Undo করার পর Updated Data JSON File-এ Save করা হয়।
- Undo সফল হলে True Return করা হয়।
"""