#structures.py (Tree, Recursion, Queue, Graph)

from collections import Counter, deque

class TreeNode:
    def __init__(self, name):
        self.name = name
        self.children = []

    def add_child(self, child):
        self.children.append(child)
        return child

def build_category_tree():
    root = TreeNode("সব বই")
    root.add_child(TreeNode("উপন্যাস"))
    science = root.add_child(TreeNode("বিজ্ঞান"))
    science.add_child(TreeNode("পদার্থবিজ্ঞান"))
    science.add_child(TreeNode("জীববিজ্ঞান"))
    root.add_child(TreeNode("ইতিহাস"))
    root.add_child(TreeNode("কবিতা"))
    tech = root.add_child(TreeNode("প্রযুক্তি"))
    tech.add_child(TreeNode("প্রোগ্রামিং"))
    return root

def count_books(node, counts):
    total = counts.get(node.name, 0)
    for child in node.children:
        total += count_books(child, counts)
    return total

def tree_to_dict(node, counts):
    return {
        "name": node.name,
        "count": count_books(node, counts),
        "children": [tree_to_dict(c, counts) for c in node.children],
    }

class WaitingList:
    def __init__(self):
        self.queue = deque()

    def join(self, person, book_title):
        self.queue.append({"person": person, "book": book_title})

    def serve(self):
        if not self.queue:
            return None
        return self.queue.popleft()

    def to_list(self):
        return list(self.queue)

def build_graph(books):
    graph = {b.id: set() for b in books}
    for a in books:
        for b in books:
            if a.id != b.id and (a.author == b.author or a.category == b.category):
                graph[a.id].add(b.id)
    return graph

def related_books(graph, start_id, max_depth=2):
    visited = {start_id}
    queue = deque([(start_id, 0)])
    found = []
    while queue:
        current, depth = queue.popleft()
        if depth == max_depth:
            continue
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                found.append(neighbor)
                queue.append((neighbor, depth + 1))
    return found

"""
# Counter এবং deque Import করছি।
# Counter দিয়ে Data Count করা যায়।
# deque দিয়ে Queue তৈরি এবং পরিচালনা করা যায়।
from collections import Counter, deque


# Tree-এর প্রতিটি Node তৈরি করার জন্য TreeNode Class তৈরি করছি।
class TreeNode:

    def __init__(self, name):
        # Node-এর নাম Store করছি।
        self.name = name

        # এই Node-এর Child Node-গুলো রাখার জন্য Empty List তৈরি করছি।
        self.children = []


    def add_child(self, child):
        # বর্তমান Node-এর Children List-এ নতুন Child যোগ করছি।
        self.children.append(child)

        # যোগ করা Child Node-টি Return করছি।
        return child


# Library-এর Book Category Tree তৈরি করার Function।
def build_category_tree():

    # Root Node তৈরি করছি, যা পুরো Category Tree-এর শুরু।
    root = TreeNode("সব বই")

    # Root-এর অধীনে উপন্যাস Category যোগ করছি।
    root.add_child(TreeNode("উপন্যাস"))

    # বিজ্ঞান Category তৈরি করে science Variable-এ রাখছি।
    science = root.add_child(TreeNode("বিজ্ঞান"))

    # বিজ্ঞানের অধীনে পদার্থবিজ্ঞান Category যোগ করছি।
    science.add_child(TreeNode("পদার্থবিজ্ঞান"))

    # বিজ্ঞানের অধীনে জীববিজ্ঞান Category যোগ করছি।
    science.add_child(TreeNode("জীববিজ্ঞান"))

    # Root-এর অধীনে ইতিহাস Category যোগ করছি।
    root.add_child(TreeNode("ইতিহাস"))

    # Root-এর অধীনে কবিতা Category যোগ করছি।
    root.add_child(TreeNode("কবিতা"))

    # প্রযুক্তি Category তৈরি করে tech Variable-এ রাখছি।
    tech = root.add_child(TreeNode("প্রযুক্তি"))

    # প্রযুক্তির অধীনে প্রোগ্রামিং Category যোগ করছি।
    tech.add_child(TreeNode("প্রোগ্রামিং"))

    # সম্পূর্ণ Category Tree-এর Root Return করছি।
    return root


# নির্দিষ্ট Category এবং তার Child Category-তে মোট কতটি Book আছে তা Count করছি।
# এটি একটি Recursive Function।
def count_books(node, counts):

    # counts Dictionary থেকে বর্তমান Category-এর Book Count নিচ্ছি।
    # Category না থাকলে Default হিসেবে 0 নিচ্ছি।
    total = counts.get(node.name, 0)

    # বর্তমান Node-এর প্রতিটি Child Node-এর জন্য Loop চালাচ্ছি।
    for child in node.children:

        # Recursive Function দিয়ে Child Category-এর Book Count বের করছি।
        # সেই Count বর্তমান Total-এর সঙ্গে যোগ করছি।
        total += count_books(child, counts)

    # বর্তমান Category এবং তার সব Child Category-এর মোট Book Count Return করছি।
    return total


# Tree-কে Dictionary Format-এ Convert করার Function।
def tree_to_dict(node, counts):

    # Dictionary তৈরি করে Category-এর Name, Book Count এবং Children Return করছি।
    return {
        # বর্তমান Node-এর নাম।
        "name": node.name,

        # বর্তমান Category এবং তার সব Subcategory-এর মোট Book Count।
        "count": count_books(node, counts),

        # Recursive Function ব্যবহার করে প্রতিটি Child Node-কে Dictionary-তে Convert করছি।
        "children": [tree_to_dict(c, counts) for c in node.children],
    }


# Book Reservation-এর জন্য WaitingList Class তৈরি করছি।
class WaitingList:

    def __init__(self):

        # deque ব্যবহার করে একটি Empty Queue তৈরি করছি।
        self.queue = deque()


    # নতুন কোনো Person-কে Waiting List-এ যোগ করার Function।
    def join(self, person, book_title):

        # Person এবং Book-এর নাম Dictionary আকারে Queue-এর শেষে যোগ করছি।
        self.queue.append({"person": person, "book": book_title})


    # Queue-এর প্রথম Person-কে Service দেওয়ার Function।
    def serve(self):

        # Queue Empty কি না Check করছি।
        if not self.queue:

            # Queue Empty হলে None Return করছি।
            return None

        # Queue-এর প্রথম Person-কে বের করছি এবং Queue থেকে Remove করছি।
        return self.queue.popleft()


    # সম্পূর্ণ Waiting List-কে Python List হিসেবে Return করছি।
    def to_list(self):

        # deque-কে সাধারণ Python List-এ Convert করছি।
        return list(self.queue)


# Book-গুলোর মধ্যে Relationship তৈরি করার জন্য Graph তৈরি করছি।
def build_graph(books):

    # প্রতিটি Book ID-এর জন্য একটি Empty Set তৈরি করছি।
    # Set-এর মধ্যে Related Book-গুলোর ID Store হবে।
    graph = {b.id: set() for b in books}

    # প্রথম Book-এর জন্য Loop চালাচ্ছি।
    for a in books:

        # প্রতিটি Book-এর সঙ্গে অন্য Book Compare করছি।
        for b in books:

            # একই Book যেন নিজের সঙ্গে Related না হয় তা Check করছি।
            # Author অথবা Category একই হলে Book দুটি Related হবে।
            if a.id != b.id and (a.author == b.author or a.category == b.category):

                # Related Book-এর ID Graph-এর মধ্যে Add করছি।
                graph[a.id].add(b.id)

    # তৈরি করা Graph Return করছি।
    return graph


# নির্দিষ্ট একটি Book-এর সঙ্গে Related Books খুঁজে বের করার Function।
# BFS (Breadth-First Search) Algorithm ব্যবহার করছি।
def related_books(graph, start_id, max_depth=2):

    # যে Book দিয়ে Search শুরু করছি সেটিকে Visited Set-এ রাখছি।
    visited = {start_id}

    # BFS-এর জন্য Queue তৈরি করছি।
    # প্রতিটি Item-এর মধ্যে Book ID এবং তার Depth থাকবে।
    # শুরুতে Starting Book-এর Depth হলো 0।
    queue = deque([(start_id, 0)])

    # খুঁজে পাওয়া Related Book-গুলোর ID রাখার জন্য Empty List তৈরি করছি।
    found = []

    # Queue Empty না হওয়া পর্যন্ত Loop চলবে।
    while queue:

        # Queue থেকে প্রথম Book ID এবং তার Depth বের করছি।
        current, depth = queue.popleft()

        # নির্ধারিত Maximum Depth-এ পৌঁছে গেলে আর সামনে Search করব না।
        if depth == max_depth:
            continue

        # বর্তমান Book-এর সঙ্গে Connected প্রতিটি Neighbor Book Check করছি।
        for neighbor in graph.get(current, []):

            # Neighbor Book আগে Visit করা না হলে সেটি Process করব।
            if neighbor not in visited:

                # Book-টিকে Visited হিসেবে Mark করছি।
                visited.add(neighbor)

                # Related Book-এর ID found List-এ যোগ করছি।
                found.append(neighbor)

                # Neighbor Book-কে Queue-তে যোগ করছি।
                # এর Depth হবে বর্তমান Depth + 1।
                queue.append((neighbor, depth + 1))

    # সব Related Book-এর ID Return করছি।
    return found

"""