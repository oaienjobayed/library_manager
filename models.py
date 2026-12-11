from storage import load_books, save_books
from collections import Counter
from algorithm import LinkedList, binary_search
from structures import (WaitingList, build_category_tree, tree_to_dict,
                        build_graph, related_books)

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
        self.history = LinkedList()
        self.waiting = WaitingList()

    def _save(self):
        save_books([b.to_dict() for b in self.books])

    def _next_id(self):
        return max((b.id for b in self.books), default=0) + 1

    def add_book(self, title, author, year, category):
        book = Book(self._next_id(), title, author, int(year), category)
        self.books.append(book)
        self.undo_stack.append(("add", book.id))
        self.history.add_first(f"বই যোগ: {title}")
        self._save()
        return book

    def delete_book(self, book_id):
        for book in self.books:
            if book.id == book_id:
                self.books.remove(book)
                self.undo_stack.append(("delete", book))
                self.history.add_first(f"বই মোছা: {book.title}")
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
                self.history.add_first("আনডু করা হলো")
            self._save()
            return True

    def find_by_year(self,year):
        ordered = self.sort_books(self.books, "year")
        years = [b.year for b in ordered]
        i = binary_search(years, year)
        if i == -1:
            return []
        left = right = i
        while left > 0 and years[left - 1] == year:
            left -= 1
        while right < len(years) - 1 and years[right + 1] == years:
            right += 1
        return ordered[left:right + 1]

    def category_tree(self):
        counts = Counter(b.category for b in self.books)
        return tree_to_dict(build_category_tree(), counts)

    def related(self, book_id):
        graph = build_graph(self.books)
        ids = related_books(graph, book_id)
        return [b for b in self.books if b.id in ids]

"""
class Library:

    def __init__(self):
        # Constructor: Library Class-এর Object তৈরি হলে এটি Automatically Run হবে।

        # load_books() দিয়ে JSON File থেকে সব বইয়ের Data Load করছি।
        # Book.from_dict(d) দিয়ে প্রতিটি Dictionary-কে Book Object-এ Convert করছি।
        # সব Book Object self.books List-এর মধ্যে Store হচ্ছে।
        self.books = [Book.from_dict(d) for d in load_books()]

        # Undo করার জন্য আগের Actions-গুলো এখানে Store রাখব।
        self.undo_stack = []


    def _save(self):
        # Library-এর সব Book Object-কে Dictionary-তে Convert করছি।
        # b.to_dict() প্রতিটি Book-এর Data Dictionary বানায়।
        # save_books() দিয়ে সেই Data JSON File-এ Save করছি।
        save_books([b.to_dict() for b in self.books])


    def _next_id(self):
        # Library-তে থাকা সব বইয়ের ID Check করছি।
        # max() দিয়ে সবচেয়ে বড় ID বের করছি।
        # default=0 মানে কোনো বই না থাকলে 0 ধরবে।
        # +1 দিয়ে নতুন বইয়ের জন্য পরবর্তী Unique ID তৈরি করছি।
        return max((b.id for b in self.books), default=0) + 1


    def add_book(self, title, author, year, category):
        # নতুন Book Object তৈরি করছি।
        # _next_id() দিয়ে নতুন ID তৈরি হচ্ছে।
        # int(year) দিয়ে Year-কে Integer-এ Convert করছি।
        book = Book(self._next_id(), title, author, int(year), category)

        # নতুন Book-টি books List-এর মধ্যে Add করছি।
        self.books.append(book)

        # Undo করার জন্য Add Action এবং Book ID Stack-এ রাখছি।
        self.undo_stack.append(("add", book.id))

        # নতুন Book-এর Data JSON File-এ Save করছি।
        self._save()

        # তৈরি হওয়া Book Object Return করছি।
        return book


    def delete_book(self, book_id):
        # Library-এর প্রতিটি Book Check করছি।
        for book in self.books:

            # Book-এর ID এবং User-এর দেওয়া ID Match করছে কি না Check করছি।
            if book.id == book_id:

                # ID Match হলে সেই Book-টি List থেকে Remove করছি।
                self.books.remove(book)

                # Undo করার জন্য Delete Action এবং Book Object Stack-এ রাখছি।
                self.undo_stack.append(("delete", book))

                # Updated Book List JSON File-এ Save করছি।
                self._save()

                # Delete সফল হলে True Return করছি।
                return True

        # কোনো Book-এর ID Match না করলে False Return করছি।
        return False


    def search(self, query):
        # Search Query-কে ছোট হাতের অক্ষরে Convert করছি।
        # এতে বড় হাতের ও ছোট হাতের অক্ষরের পার্থক্য থাকবে না।
        query = query.lower()

        # List Comprehension ব্যবহার করে সব Book Search করছি।
        # Title অথবা Author-এর মধ্যে Query থাকলে সেই Book Return হবে।
        return [b for b in self.books
                if query in b.title.lower() or query in b.author.lower()]


    def sort_books(self, books, key):
        # sorted() দিয়ে Book List Sort করছি।
        # key দিয়ে নির্ধারণ করছি কোন Attribute অনুযায়ী Sort হবে।
        # lambda b দিয়ে প্রতিটি Book Object নেওয়া হচ্ছে।
        # getattr(b, key) দিয়ে Book-এর নির্দিষ্ট Attribute-এর Value পাওয়া যায়।
        # যেমন: key="title" দিলে Title অনুযায়ী Sort হবে।
        return sorted(books, key=lambda b: getattr(b, key))


    def undo(self):
        # Undo করার মতো কোনো Action Stack-এ আছে কি না Check করছি।
        if not self.undo_stack:
            # কোনো Previous Action না থাকলে False Return করছি।
            return False

        # Stack থেকে সর্বশেষ Action বের করছি এবং সেটি Remove করছি।
        # action-এ Action-এর নাম এবং data-তে সংশ্লিষ্ট ID বা Book থাকবে।
        action, data = self.undo_stack.pop()

        # সর্বশেষ Action যদি Add হয়ে থাকে, তাহলে সেই Book Remove করব।
        if action == "add":
            self.books = [b for b in self.books if b.id != data]

        # অন্যথায় Delete করা Book-টি আবার Library-তে Add করব।
        else:
            self.books.append(data)

        # Undo করার পর Updated Data JSON File-এ Save করছি।
        self._save()

        # Undo সফল হলে True Return করছি।
        return True

"""