"app py correction code"
"""
# Flask থেকে প্রয়োজনীয় module import করা
from flask import Flask, jsonify, request, send_from_directory

# Library class import করা, যেখানে বই সংক্রান্ত মূল কাজগুলো করা হয়
from models import Library

# Linear Search ও Binary Search-এর speed compare করার function import করা
from algorithm import compare_search_speed


# Flask application তৈরি করা
app = Flask(__name__)

# Library class-এর object তৈরি করা
library = Library()


# Home page-এর route
@app.route("/")
def home():
    # static folder থেকে index.html file browser-এ পাঠানো
    return send_from_directory("static", "index.html")


# সব বই দেখার এবং search/sort করার API
@app.route("/api/books", methods=["GET"])
def get_books():
    # URL থেকে q parameter নিয়ে search query তৈরি করা
    query = request.args.get("q", "")

    # URL থেকে sort parameter নেওয়া, default হবে title
    sort_key = request.args.get("sort", "title")

    # শুধু title, author অথবা year অনুযায়ী sorting করা যাবে
    # অন্য কোনো value এলে default হিসেবে title ব্যবহার হবে
    if sort_key not in ("title", "author", "year"):
        sort_key = "title"

    # Search query অনুযায়ী বই খুঁজে বের করা
    found = library.search(query)

    # পাওয়া বইগুলো নির্দিষ্ট field অনুযায়ী সাজানো
    ordered = library.sort_books(found, sort_key)

    # JSON format-এ total book এবং পাওয়া বইগুলো return করা
    return jsonify({
        "total": len(library.books),
        "books": [b.to_dict() for b in ordered],
    })


# নতুন বই যোগ করার API
@app.route("/api/books", methods=["POST"])
def add_book():
    # Request body থেকে JSON data নেওয়া
    data = request.get_json()

    # বইয়ের নাম ও লেখকের নাম নেওয়া এবং অতিরিক্ত space বাদ দেওয়া
    title = data.get("title", "").strip()
    author = data.get("author", "").strip()

    # বইয়ের নাম অথবা লেখকের নাম না থাকলে error return করা
    if not title or not author:
        return jsonify({
            "error": "you have to give book name and author name both!"
        }), 400

    # Year-কে integer-এ convert করার চেষ্টা করা
    try:
        year = int(data.get("year"))

    # Year convert করা না গেলে error return করা
    except (TypeError, ValueError):
        return jsonify({
            "error": "write the year, example: 2022"
        }), 400

    # Library-এর add_book method ব্যবহার করে নতুন বই যোগ করা
    book = library.add_book(title, author, year, data.get("category", ""))

    # নতুন বইয়ের data JSON হিসেবে return করা
    # 201 মানে নতুন resource সফলভাবে তৈরি হয়েছে
    return jsonify(book.to_dict()), 201


# নির্দিষ্ট ID দিয়ে বই delete করার API
@app.route("/api/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):

    # Library-এর delete_book method দিয়ে বই delete করার চেষ্টা করা
    if library.delete_book(book_id):

        # Delete সফল হলে success response পাঠানো
        return jsonify({"ok": True})

    # বইটি না পাওয়া গেলে 404 error পাঠানো
    return jsonify({"error": "this book in not found"}), 404


# সর্বশেষ কাজ Undo করার API
@app.route("/api/undo", methods=["POST"])
def undo():

    # Library-এর undo method দিয়ে আগের কাজটি ফিরিয়ে আনার চেষ্টা করা
    if library.undo():

        # Undo সফল হলে success response পাঠানো
        return jsonify({"ok": True})

    # Undo করার মতো কোনো কাজ না থাকলে error পাঠানো
    return jsonify({"error": "there is nothing have to undo"}), 400


# নির্দিষ্ট সালের বই খুঁজে বের করার API
@app.route("/api/books/year/<int:year>")
def books_by_year(year):

    # নির্দিষ্ট year অনুযায়ী বই খুঁজে JSON হিসেবে return করা
    return jsonify({
        "books": [b.to_dict() for b in library.find_by_year(year)]
    })


# নির্দিষ্ট বইয়ের সঙ্গে Related বই খুঁজে বের করার API
@app.route("/api/books/<int:book_id>/related")
def book_related(book_id):

    # Book ID অনুযায়ী related books খুঁজে JSON হিসেবে পাঠানো
    return jsonify({
        "books": [b.to_dict() for b in library.related(book_id)]
    })


# Library-এর search history দেখার API
@app.route("/api/history")
def history():

    # সর্বশেষ ১০টি history item return করা
    return jsonify({
        "items": library.history.to_list(10)
    })


# বইয়ের Category Tree দেখার API
@app.route("/api/categories")
def categories():

    # Library-এর category_tree method থেকে category data নেওয়া
    return jsonify(library.category_tree())


# Waiting List-এর সব তথ্য দেখার API
@app.route("/api/waiting", methods=["GET"])
def waiting_list():

    # Queue-এর সব waiting item JSON হিসেবে return করা
    return jsonify({
        "items": library.waiting.to_list()
    })


# Waiting List-এ নতুন ব্যক্তিকে যোগ করার API
@app.route("/api/waiting", methods=["POST"])
def waiting_join():

    # Request body থেকে JSON data নেওয়া
    data = request.get_json()

    # ব্যক্তির নাম ও বইয়ের নাম নেওয়া এবং অতিরিক্ত space বাদ দেওয়া
    person = data.get("person", "").strip()
    book = data.get("book", "").strip()

    # নাম অথবা বইয়ের নাম না থাকলে error return করা
    if not person or not book:
        return jsonify({
            "error": "নাম আর বইয়ের নাম দুটোই দিতে হবে"
        }), 400

    # Waiting Queue-তে নতুন ব্যক্তি যোগ করা
    library.waiting.join(person, book)

    # সফলভাবে যোগ হলে 201 status code পাঠানো
    return jsonify({"ok": True}), 201


# Waiting List থেকে পরবর্তী ব্যক্তিকে Serve করার API
@app.route("/api/waiting/serve", methods=["POST"])
def waiting_serve():

    # Queue থেকে প্রথম ব্যক্তিকে বের করে আনা
    served = library.waiting.serve()

    # Waiting List ফাঁকা থাকলে error পাঠানো
    if served is None:
        return jsonify({
            "error": "অপেক্ষার তালিকা ফাঁকা"
        }), 400

    # সফল হলে যাকে serve করা হয়েছে তার তথ্য return করা
    return jsonify({
        "ok": True,
        "served": served
    })


# Search Speed Comparison দেখার API
@app.route("/api/speed")
def speed():

    # Linear Search এবং Binary Search-এর performance result পাঠানো
    return jsonify(compare_search_speed())


# এই file সরাসরি run করলে Flask server চালু হবে
if __name__ == "__main__":

    # debug=True দিলে development-এর সময় error details দেখা যায়
    # এবং code পরিবর্তন করলে server automatically reload হয়
    app.run(debug=True)
"""

#model py correction code
"""

# storage.py থেকে বইয়ের ডেটা Load এবং Save করার function import করছি
from storage import load_books, save_books

# Counter দিয়ে প্রতিটি Category-তে কতগুলো বই আছে তা গণনা করব
from collections import Counter

# algorithm.py থেকে LinkedList এবং Binary Search import করছি
from algorithm import LinkedList, binary_search

# structures.py থেকে বিভিন্ন Data Structure এবং function import করছি
from structures import (
    WaitingList,
    build_category_tree,
    tree_to_dict,
    build_graph,
    related_books
)


# ==========================================
# 1. BOOK CLASS (OOP)
# ==========================================

# Book নামে একটি Class তৈরি করছি
class Book:

    # Constructor: নতুন Book object তৈরি হলে এটি automatically call হবে
    def __init__(self, book_id, title, author, year, category):

        # বইয়ের ID object-এর মধ্যে সংরক্ষণ করছি
        self.id = book_id

        # বইয়ের নাম সংরক্ষণ করছি
        self.title = title

        # লেখকের নাম সংরক্ষণ করছি
        self.author = author

        # প্রকাশের সাল সংরক্ষণ করছি
        self.year = year

        # বইয়ের Category সংরক্ষণ করছি
        self.category = category

    # Book object-কে Dictionary-তে convert করার method
    def to_dict(self):

        # বইয়ের সব তথ্য Dictionary আকারে return করছি
        return {
            "id": self.id,
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "category": self.category
        }

    # Static method: Dictionary থেকে Book object তৈরি করে
    @staticmethod
    def from_dict(data):

        # Dictionary থেকে value নিয়ে নতুন Book object তৈরি করছি
        return Book(
            data["id"],
            data["title"],
            data["author"],
            data["year"],
            data["category"]
        )


# ==========================================
# 2. LIBRARY CLASS
# ==========================================

# Library নামে একটি Class তৈরি করছি
class Library:

    # Library object তৈরি হলে Constructor execute হবে
    def __init__(self):

        # JSON file থেকে বইয়ের তথ্য load করে Book object-এর List তৈরি করছি
        self.books = [Book.from_dict(d) for d in load_books()]

        # Undo করার জন্য Stack তৈরি করছি
        self.undo_stack = []

        # বইয়ের History সংরক্ষণের জন্য LinkedList তৈরি করছি
        self.history = LinkedList()

        # Waiting list পরিচালনার জন্য WaitingList object তৈরি করছি
        self.waiting = WaitingList()

    # ==========================================
    # 3. SAVE BOOKS
    # ==========================================

    # বইয়ের বর্তমান তথ্য JSON file-এ save করার private method
    def _save(self):

        # প্রতিটি Book object-কে Dictionary বানিয়ে JSON file-এ save করছি
        save_books([b.to_dict() for b in self.books])

    # ==========================================
    # 4. GENERATE NEXT BOOK ID
    # ==========================================

    # নতুন বইয়ের জন্য automatically ID generate করার method
    def _next_id(self):

        # সব বইয়ের ID থেকে সর্বোচ্চ ID বের করে তার সাথে 1 যোগ করছি
        return max((b.id for b in self.books), default=0) + 1

    # ==========================================
    # 5. ADD BOOK
    # ==========================================

    # Library-তে নতুন বই যোগ করার method
    def add_book(self, title, author, year, category):

        # নতুন ID তৈরি করে Book object বানাচ্ছি
        # int(year) দিয়ে year-কে Integer-এ convert করছি
        book = Book(self._next_id(), title, author, int(year), category)

        # নতুন Book object-টি books List-এ যোগ করছি
        self.books.append(book)

        # Undo Stack-এ add action এবং book ID রাখছি
        self.undo_stack.append(("add", book.id))

        # History LinkedList-এর শুরুতে বই যোগ করার তথ্য রাখছি
        self.history.add_first(f"বই যোগ: {title}")

        # পরিবর্তিত বইয়ের তথ্য JSON file-এ save করছি
        self._save()

        # তৈরি করা Book object return করছি
        return book

    # ==========================================
    # 6. DELETE BOOK
    # ==========================================

    # ID দিয়ে কোনো বই Delete করার method
    def delete_book(self, book_id):

        # books List-এর প্রতিটি বই check করছি
        for book in self.books:

            # বইটির ID এবং দেওয়া ID একই কি না check করছি
            if book.id == book_id:

                # List থেকে বইটি remove করছি
                self.books.remove(book)

                # Undo করার জন্য deleted Book object Stack-এ রাখছি
                self.undo_stack.append(("delete", book))

                # History-তে বই মোছার তথ্য যোগ করছি
                self.history.add_first(f"বই মোছা: {book.title}")

                # পরিবর্তন JSON file-এ save করছি
                self._save()

                # সফলভাবে Delete হলে True return করছি
                return True

        # কোনো বইয়ের ID না মিললে False return করছি
        return False

    # ==========================================
    # 7. SEARCH BOOK
    # ==========================================

    # বইয়ের নাম অথবা লেখকের নাম দিয়ে Search করার method
    def search(self, query):

        # Search query-কে lowercase করছি
        # যাতে বড় হাতের ও ছোট হাতের অক্ষরের সমস্যা না হয়
        query = query.lower()

        # List Comprehension ব্যবহার করে matching বইগুলো return করছি
        return [
            b for b in self.books
            if query in b.title.lower() or query in b.author.lower()
        ]

    # ==========================================
    # 8. SORT BOOKS
    # ==========================================

    # নির্দিষ্ট Key অনুযায়ী বই Sort করার method
    def sort_books(self, books, key):

        # sorted() দিয়ে বইগুলো Sort করছি
        # Lambda দিয়ে কোন Attribute অনুযায়ী Sort হবে তা নির্ধারণ করছি
        return sorted(books, key=lambda b: getattr(b, key))

    # ==========================================
    # 9. UNDO OPERATION (STACK)
    # ==========================================

    # সর্বশেষ Add অথবা Delete action Undo করার method
    def undo(self):

        # Undo Stack খালি কি না check করছি
        if not self.undo_stack:

            # Stack খালি হলে Undo করা সম্ভব নয়
            return False

        # Stack থেকে সর্বশেষ Action বের করছি (LIFO)
        action, data = self.undo_stack.pop()

        # সর্বশেষ Action যদি Add হয়ে থাকে
        if action == "add":

            # যে বইটি Add করা হয়েছিল সেটি Remove করছি
            self.books = [b for b in self.books if b.id != data]

        # অন্যথায় সর্বশেষ Action Delete ছিল
        else:

            # Deleted Book আবার Library-তে যোগ করছি
            self.books.append(data)

            # History-তে Undo করার তথ্য যোগ করছি
            self.history.add_first("আনডু করা হলো")

        # Undo করার পর JSON file update করছি
        self._save()

        # Undo সফল হলে True return করছি
        return True

    # ==========================================
    # 10. FIND BOOK BY YEAR (BINARY SEARCH)
    # ==========================================

    # নির্দিষ্ট Year দিয়ে বই খুঁজে বের করার method
    def find_by_year(self, year):

        # প্রথমে Year অনুযায়ী বইগুলো Sort করছি
        ordered = self.sort_books(self.books, "year")

        # Sorted Book List থেকে শুধু Year-এর List তৈরি করছি
        years = [b.year for b in ordered]

        # Binary Search ব্যবহার করে নির্দিষ্ট Year খুঁজছি
        i = binary_search(years, year)

        # Year পাওয়া না গেলে empty List return করছি
        if i == -1:
            return []

        # পাওয়া Index থেকে বাম এবং ডান দিকে Search শুরু করছি
        left = right = i

        # বাম পাশে একই Year-এর বই থাকলে বামে এগোচ্ছি
        while left > 0 and years[left - 1] == year:
            left -= 1

        # ডান পাশে একই Year-এর বই থাকলে ডানে এগোচ্ছি
        while right < len(years) - 1 and years[right + 1] == year:
            right += 1

        # একই Year-এর সব বইয়ের List return করছি
        return ordered[left:right + 1]

    # ==========================================
    # 11. CATEGORY TREE
    # ==========================================

    # Category অনুযায়ী Tree তৈরি করার method
    def category_tree(self):

        # Counter দিয়ে প্রতিটি Category-তে বইয়ের সংখ্যা গণনা করছি
        counts = Counter(b.category for b in self.books)

        # Category Tree তৈরি করে Dictionary-তে convert করছি
        return tree_to_dict(build_category_tree(), counts)

    # ==========================================
    # 12. RELATED BOOKS (GRAPH)
    # ==========================================

    # একটি বইয়ের সাথে Related বইগুলো খুঁজে বের করার method
    def related(self, book_id):

        # Library-এর বইগুলো ব্যবহার করে Graph তৈরি করছি
        graph = build_graph(self.books)

        # Graph ব্যবহার করে নির্দিষ্ট বইয়ের Related ID খুঁজছি
        ids = related_books(graph, book_id)

        # Related ID অনুযায়ী Book object-এর List return করছি
        return [b for b in self.books if b.id in ids]
"""
