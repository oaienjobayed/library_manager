"models.py লেখো (OOP + Core Python)"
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