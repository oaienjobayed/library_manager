from flask import Flask, jsonify, request, send_from_directory
from models import Library
from algorithm import compare_search_speed

app = Flask(__name__)
library = Library()


@app.route("/")
def home():
    return send_from_directory("static", "index.html")


@app.route("/api/books", methods=["GET"])
def get_books():
    query = request.args.get("q", "")
    sort_key = request.args.get("sort", "title")
    if sort_key not in ("title", "author", "year"):
        sort_key = "title"
    found = library.search(query)
    ordered = library.sort_books(found, sort_key)
    return jsonify({
        "total": len(library.books),
        "books": [b.to_dict() for b in ordered],
    })

@app.route("/api/books", methods=["POST"])
def add_book():
    data = request.get_json()
    title = data.get("title", "").strip()
    author = data.get("author", "").strip()
    if not title or not author:
        return jsonify({"error": "you have to give book name and author name both!"}), 400
    try:
        year = int(data.get("year"))
    except (TypeError, ValueError):
        return jsonify({"error": "write the year, example: 2022"}), 400
    book = library.add_book(title, author, year, data.get("category", ""))
    return jsonify(book.to_dict()), 201


@app.route("/api/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    if library.delete_book(book_id):
        return jsonify({"ok": True})
    return jsonify({"error": "this book in not found"}), 404

@app.route("/api/undo", methods=["POST"])
def undo():
    if library.undo():
        return jsonify({"ok": True})
    return jsonify({"error": "there is nothing have to undo"}), 400

@app.route("/api/books/year/<int:year>")
def books_by_year(year):
    return jsonify({"books": [b.to_dict() for b in library.find_by_year(year)]})


@app.route("/api/books/<int:book_id>/related")
def book_related(book_id):
    return jsonify({"books": [b.to_dict() for b in library.related(book_id)]})


@app.route("/api/history")
def history():
    return jsonify({"items": library.history.to_list(10)})


@app.route("/api/categories")
def categories():
    return jsonify(library.category_tree())


@app.route("/api/waiting", methods=["GET"])
def waiting_list():
    return jsonify({"items": library.waiting.to_list()})


@app.route("/api/waiting", methods=["POST"])
def waiting_join():
    data = request.get_json()
    person = data.get("person", "").strip()
    book = data.get("book", "").strip()
    if not person or not book:
        return jsonify({"error": "নাম আর বইয়ের নাম দুটোই দিতে হবে"}), 400
    library.waiting.join(person, book)
    return jsonify({"ok": True}), 201


@app.route("/api/waiting/serve", methods=["POST"])
def waiting_serve():
    served = library.waiting.serve()
    if served is None:
        return jsonify({"error": "অপেক্ষার তালিকা ফাঁকা"}), 400
    return jsonify({"ok": True, "served": served})


@app.route("/api/speed")
def speed():
    return jsonify(compare_search_speed())

if __name__ == "__main__":
    app.run(debug=True)

"""

# Flask থেকে প্রয়োজনীয় Module এবং Function Import করছি।
from flask import Flask, jsonify, request, send_from_directory

# আমাদের Library Class Import করছি।
from models import Library


# Flask Application তৈরি করছি।
app = Flask(__name__)

# Library Class-এর Object তৈরি করছি।
# এর মাধ্যমে বই Add, Delete, Search এবং Undo করা যাবে।
library = Library()


# Home Page-এর জন্য Route তৈরি করছি।
@app.route("/")
def home():
    # static Folder থেকে index.html File Browser-এ পাঠাচ্ছি।
    return send_from_directory("static", "index.html")


# API তৈরি করছি, যার মাধ্যমে সব Book-এর Data পাওয়া যাবে।
# GET Method ব্যবহার করে Data Read করা হবে।
@app.route("/api/books", methods=["GET"])
def get_books():

    # URL থেকে q Parameter নিয়ে Search Query তৈরি করছি।
    # Query না থাকলে Empty String থাকবে।
    query = request.args.get("q", "")

    # URL থেকে sort Parameter নিয়ে Sort করার Key নির্ধারণ করছি।
    # Sort Key না থাকলে Default হিসেবে title ব্যবহার হবে।
    sort_key = request.args.get("sort", "title")

    # User যদি title, author অথবা year ছাড়া অন্য কিছু দেয়,
    # তাহলে Default হিসেবে title ব্যবহার করা হবে।
    if sort_key not in ("title", "author", "year"):
        sort_key = "title"

    # Library-এর Search Method ব্যবহার করে Book Search করছি।
    found = library.search(query)

    # Search করা Book-গুলো নির্দিষ্ট Key অনুযায়ী Sort করছি।
    ordered = library.sort_books(found, sort_key)

    # jsonify() দিয়ে Python Dictionary-কে JSON Response-এ Convert করছি।
    # total দিয়ে Library-তে মোট কতটি Book আছে তা পাঠাচ্ছি।
    # books দিয়ে Search এবং Sort করা Book-গুলোর Data পাঠাচ্ছি।
    return jsonify({
        "total": len(library.books),
        "books": [b.to_dict() for b in ordered],
    })


# নতুন Book Add করার জন্য POST API তৈরি করছি।
@app.route("/api/books", methods=["POST"])
def add_book():

    # User-এর পাঠানো JSON Data গ্রহণ করছি।
    data = request.get_json()

    # JSON থেকে Book-এর Title নিচ্ছি।
    # strip() দিয়ে শুরু এবং শেষের অতিরিক্ত Space Remove করছি।
    title = data.get("title", "").strip()

    # JSON থেকে Author-এর নাম নিচ্ছি।
    # strip() দিয়ে অতিরিক্ত Space Remove করছি।
    author = data.get("author", "").strip()

    # Title অথবা Author Empty থাকলে Error Response পাঠাচ্ছি।
    if not title or not author:
        return jsonify({"error": "বইয়ের নাম আর লেখক দুটোই দিতে হবে"}), 400

    # Year-কে Integer-এ Convert করার চেষ্টা করছি।
    try:
        year = int(data.get("year"))

    # Year Convert করতে সমস্যা হলে TypeError অথবা ValueError হবে।
    except (TypeError, ValueError):
        # Year সঠিকভাবে না দিলে Error Message এবং 400 Status Code পাঠাচ্ছি।
        return jsonify({"error": "সাল সংখ্যায় লিখুন, যেমন 2020"}), 400

    # Library-এর add_book() Method ব্যবহার করে নতুন Book Add করছি।
    # Category না দিলে Default হিসেবে Empty String থাকবে।
    book = library.add_book(title, author, year, data.get("category", ""))

    # নতুন Book-এর Data JSON Response হিসেবে পাঠাচ্ছি।
    # 201 Status Code বোঝায় নতুন Resource তৈরি হয়েছে।
    return jsonify(book.to_dict()), 201


# নির্দিষ্ট ID অনুযায়ী Book Delete করার API তৈরি করছি।
# <int:book_id> URL থেকে Integer Book ID গ্রহণ করবে।
@app.route("/api/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):

    # Library-এর delete_book() Method দিয়ে Book Delete করার চেষ্টা করছি।
    if library.delete_book(book_id):

        # Delete সফল হলে OK Response পাঠাচ্ছি।
        return jsonify({"ok": True})

    # Book ID না পাওয়া গেলে Error Message এবং 404 Status Code পাঠাচ্ছি।
    return jsonify({"error": "এই বইটা পাওয়া যায়নি"}), 404


# আগের Action Undo করার জন্য POST API তৈরি করছি।
@app.route("/api/undo", methods=["POST"])
def undo():

    # Library-এর undo() Method ব্যবহার করে সর্বশেষ Action Undo করছি।
    if library.undo():

        # Undo সফল হলে OK Response পাঠাচ্ছি।
        return jsonify({"ok": True})

    # Undo করার মতো কোনো Action না থাকলে Error এবং 400 Status Code পাঠাচ্ছি।
    return jsonify({"error": "আনডু করার মতো কিছু নেই"}), 400


# Check করছি Python File সরাসরি Run করা হয়েছে কি না।
if __name__ == "__main__":

    # Flask Development Server চালু করছি।
    # debug=True থাকলে Development-এর সময় Error Details দেখা যায়
    # এবং Code পরিবর্তন করলে Server Automatically Reload হয়।
    app.run(debug=True)
"""