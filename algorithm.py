#algorithms.py (Binary search, Time complexity, Linked list)
import time

def linear_search(numbers, target):
    for i, n in enumerate(numbers):
        if n == target:
            return i
    return -1

def binary_search(numbers, target):
    low, high = 0, len(numbers) - 1
    while low <= high:
        mid = (low + high) // 2
        if numbers[mid] == target:
            return mid
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def compare_search_speed(size=200000):
    numbers = list(range(size))
    target = size - 1

    start = time.perf_counter()
    linear_search(numbers, target)
    linear_ms = (time.perf_counter() - start) * 1000

    start = time.perf_counter()
    binary_search(numbers, target)
    binary_ms = (time.perf_counter() - start) * 1000

    return {
        "size": size,
        "linear_ms": round(linear_ms, 3),
        "binary_ms": round(binary_ms, 5),
    }

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def add_first(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node
        self.size += 1

    def to_list(self, limit=None):
        items = []
        current = self.head
        while current and (limit is None or len(items) < limit):
            items.append(current.data)
            current = current.next
        return items
"""
# time Module Import করছি।
# এটি দিয়ে কোনো Code Execute হতে কত সময় লাগে তা Measure করতে পারব।
import time


# Linear Search Function তৈরি করছি।
def linear_search(numbers, target):

    # enumerate() দিয়ে List-এর প্রতিটি Element এবং তার Index পাচ্ছি।
    for i, n in enumerate(numbers):

        # List-এর কোনো Element target-এর সমান কি না Check করছি।
        if n == target:

            # Match পেলে সেই Element-এর Index Return করছি।
            return i

    # পুরো List Search করার পরও Match না পেলে -1 Return করছি।
    return -1


# Binary Search Function তৈরি করছি।
def binary_search(numbers, target):

    # low হলো Search-এর শুরু Index এবং high হলো শেষ Index।
    low, high = 0, len(numbers) - 1

    # যতক্ষণ Search করার মতো Range থাকবে, ততক্ষণ Loop চলবে।
    while low <= high:

        # Search Range-এর Middle Index বের করছি।
        # // ব্যবহার করায় Integer Result পাওয়া যাবে।
        mid = (low + high) // 2

        # Middle Element target-এর সমান কি না Check করছি।
        if numbers[mid] == target:

            # Match পেলে Middle Index Return করছি।
            return mid

        # Middle Element target-এর চেয়ে ছোট হলে
        # Search-এর বাম পাশ বাদ দিয়ে ডান পাশে Search করব।
        elif numbers[mid] < target:
            low = mid + 1

        # Middle Element target-এর চেয়ে বড় হলে
        # Search-এর ডান পাশ বাদ দিয়ে বাম পাশে Search করব।
        else:
            high = mid - 1

    # Search করার পরও Target না পেলে -1 Return করছি।
    return -1


# Linear Search এবং Binary Search-এর Speed Compare করার Function।
# size=200000 হলো Default Value, অর্থাৎ Default List-এ 200000টি Number থাকবে।
def compare_search_speed(size=200000):

    # 0 থেকে size-1 পর্যন্ত Number দিয়ে একটি List তৈরি করছি।
    numbers = list(range(size))

    # List-এর সর্বশেষ Number-কে Search Target হিসেবে নিচ্ছি।
    target = size - 1

    # Linear Search-এর সময় Measure শুরু করছি।
    start = time.perf_counter()

    # Linear Search চালাচ্ছি।
    linear_search(numbers, target)

    # Search শেষ হওয়ার পর অতিবাহিত সময় বের করছি।
    # * 1000 দিয়ে Second-কে Millisecond-এ Convert করছি।
    linear_ms = (time.perf_counter() - start) * 1000

    # Binary Search-এর সময় Measure শুরু করছি।
    start = time.perf_counter()

    # Binary Search চালাচ্ছি।
    binary_search(numbers, target)

    # Binary Search-এর সময় Millisecond-এ Calculate করছি।
    binary_ms = (time.perf_counter() - start) * 1000

    # Dictionary আকারে Search-এর Result Return করছি।
    # round() দিয়ে সময়ের Decimal Value নির্দিষ্ট ঘর পর্যন্ত রাখছি।
    return {
        "size": size,
        "linear_ms": round(linear_ms, 3),
        "binary_ms": round(binary_ms, 5),
    }


# Node Class তৈরি করছি।
# Linked List-এর প্রতিটি Element বা Node তৈরি করতে এটি ব্যবহার হবে।
class Node:

    def __init__(self, data):

        # Node-এর মধ্যে মূল Data Store করছি।
        self.data = data

        # next দিয়ে পরবর্তী Node-এর Address বা Reference রাখব।
        # শুরুতে পরবর্তী Node না থাকায় None রাখছি।
        self.next = None


# LinkedList Class তৈরি করছি।
# এটি দিয়ে Node-গুলোকে একটির সঙ্গে আরেকটি Connect করব।
class LinkedList:

    def __init__(self):

        # head হলো Linked List-এর প্রথম Node।
        # শুরুতে কোনো Node না থাকায় None রাখছি।
        self.head = None

        # Linked List-এ মোট কতটি Node আছে তা Count করছি।
        # শুরুতে কোনো Node নেই, তাই size = 0।
        self.size = 0


    # Linked List-এর শুরুতে নতুন Node Add করার Function।
    def add_first(self, data):

        # দেওয়া Data দিয়ে একটি নতুন Node তৈরি করছি।
        node = Node(data)

        # নতুন Node-এর next-কে বর্তমান প্রথম Node-এর সঙ্গে Connect করছি।
        self.next = self.head

        # নতুন Node-কে Linked List-এর প্রথম Node বা Head বানাচ্ছি।
        self.head = node

        # নতুন Node যোগ হওয়ায় মোট Size 1 বাড়াচ্ছি।
        self.size += 1


    # Linked List-এর Data-গুলোকে Python List-এ Convert করার Function।
    # limit=None মানে Default হিসেবে সব Node-এর Data নেওয়া হবে।
    def to_list(self, limit=None):

        # Data রাখার জন্য একটি Empty List তৈরি করছি।
        items = []

        # Traversal শুরু করার জন্য প্রথম Node-কে current হিসেবে নিচ্ছি।
        current = self.head

        # যতক্ষণ Node আছে এবং limit শেষ হয়নি, ততক্ষণ Loop চলবে।
        while current and (limit is None or len(items) < limit):

            # বর্তমান Node-এর Data items List-এ যোগ করছি।
            items.append(current.data)

            # পরবর্তী Node-এ যাওয়ার জন্য current Update করছি।
            current = current.next

        # সব Data Python List হিসেবে Return করছি।
        return items
"""




