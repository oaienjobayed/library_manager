#storage.py লেখো (File handling + Standard library)
import json
import os

FILE_PATH = os.path.join("data", "books.json")

def load_books():
    if not os.path.exists(FILE_PATH):
        return []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def save_books(books):
    os.makedirs("data", exist_ok=True)
    with open(FILE_PATH, "w", encoding="utf-8") as f:
     json.dump(books, f, ensure_ascii=False, indent=2)


"""
JSON File-এর Location নির্ধারণ করছি।
data নামে Folder-এর ভিতরে books.json ফাইল থাকবে।
Check করছি books.json ফাইলটি আছে কি না।
File না থাকলে Empty List return করবে।
"r" মানে Read Mode, অর্থাৎ File থেকে Data পড়বে।
encoding="utf-8" বাংলা ও অন্যান্য Unicode Text পড়তে সাহায্য করে।
json.load() JSON File থেকে Data পড়ে
Python List বা Dictionary-তে Convert করে return করবে।
data Folder না থাকলে তৈরি করবে।
exist_ok=True থাকার কারণে Folder আগে থেকে থাকলে Error হবে না।
"w" মানে Write Mode, অর্থাৎ File-এ Data লিখবে।
json.dump() Python Data-কে JSON File-এ Save করবে।
ensure_ascii=False বাংলা Text ঠিকভাবে সংরক্ষণ করবে।
indent=2 JSON Data সুন্দরভাবে সাজিয়ে রাখবে।
"""