from flask import Flask, jsonify, request, send_from_directory
from models import Library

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

if __name__ == "__main__":
    app.run(debug=True)

"""
2. সব Explanation আলাদা করে Notes
1. Import Section
- Flask → Python দিয়ে Web Application তৈরি করার Framework।
- jsonify → Python Data-কে JSON Response-এ Convert করে।
- request → User-এর পাঠানো Request এবং Data গ্রহণ করে।
- send_from_directory → নির্দিষ্ট Folder থেকে File পাঠায়।
- Library → আমাদের তৈরি Library Class Import করে।
2. Flask Application তৈরি
- app = Flask(__name__) → Flask Application তৈরি করে।
- __name__ → বর্তমান Python Module-এর পরিচয় দেয়।
- library = Library() → Library Class-এর Object তৈরি করে।
- এই Object ব্যবহার করে বই Add, Delete, Search এবং Undo করা হয়।
3. Home Route
- @app.route("/") → Website-এর Home Page-এর URL নির্ধারণ করে।
- def home() → Home Page-এর Function।
- send_from_directory() → static Folder থেকে index.html Browser-এ পাঠায়।
4. GET API – get_books()
- @app.route("/api/books", methods=["GET"]) → Book-এর Data পাওয়ার API তৈরি করে।
- request.args.get("q", "") → URL থেকে Search Query গ্রহণ করে।
- request.args.get("sort", "title") → কোন Attribute অনুযায়ী Sort হবে তা গ্রহণ করে।
- if sort_key not in (...) → Valid Sort Key Check করে।
- library.search(query) → Book Search করে।
- library.sort_books(found, sort_key) → Search করা Book Sort করে।
- len(library.books) → Library-তে মোট Book-এর সংখ্যা বের করে।
- [b.to_dict() for b in ordered] → Book Object-গুলোকে Dictionary-তে Convert করে।
- jsonify() → JSON Response পাঠায়।
5. POST API – add_book()
- methods=["POST"] → নতুন Data পাঠানোর API তৈরি করে।
- request.get_json() → User-এর পাঠানো JSON Data গ্রহণ করে।
- data.get("title", "") → Book-এর Title গ্রহণ করে।
- data.get("author", "") → Author-এর নাম গ্রহণ করে।
- strip() → Text-এর শুরু ও শেষের অতিরিক্ত Space Remove করে।
- if not title or not author → Title অথবা Author দেওয়া হয়েছে কি না Check করে।
- 400 → Bad Request Status Code।
- try → কোনো Code Execute করার চেষ্টা করে।
- int() → Year-কে Integer-এ Convert করে।
- except → Error হলে সেটি Handle করে।
- library.add_book() → Library-তে নতুন Book Add করে।
- 201 → Created Status Code, অর্থাৎ নতুন Book তৈরি হয়েছে।
6. DELETE API – delete_book()
- methods=["DELETE"] → Book Delete করার API তৈরি করে।
- <int:book_id> → URL থেকে Integer Book ID গ্রহণ করে।
- library.delete_book(book_id) → নির্দিষ্ট ID-এর Book Delete করে।
- {"ok": True} → Delete সফল হয়েছে বোঝায়।
- 404 → Not Found Status Code, অর্থাৎ Book পাওয়া যায়নি।
7. POST API – undo()
- @app.route("/api/undo", methods=["POST"]) → Undo করার API তৈরি করে।
- library.undo() → সর্বশেষ Action Undo করে।
- {"ok": True} → Undo সফল হয়েছে বোঝায়।
- 400 → Undo করার মতো কোনো Action নেই বোঝায়।
8. Main Function
- if __name__ == "__main__": → Python File সরাসরি Run করা হয়েছে কি না Check করে।
- app.run() → Flask Server চালু করে।
- debug=True → Development Mode-এ Error Details এবং Automatic Reload সুবিধা দেয়। Production-এ এটি বন্ধ রাখতে হয়।
"""