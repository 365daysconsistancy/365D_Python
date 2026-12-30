# Part 2: Dictionaries (dict) — 30 Practice Questions

# Basics (1–10)

# Create User Profile:
# Create a dictionary storing a user's name, age, and city,
# then print the city.
# Test Data: {"name": "Aarav", "age": 24, "city": "Delhi"}
# Expected Output: Delhi
user_profile = {"name": "Aarav", "age": 24, "city": "Delhi"}
print(user_profile["city"])

# Safe Lookup with get(): Fetch a product's discount rate; if missing, return 0 instead of crashing.
# Test Data: discounts = {"Laptop": 10, "Mouse": 5}, item = "Keyboard"
# Expected Output: 0
discounts = {"Laptop": 10, "Mouse": 5}
item = "Keyboard"
print(discounts.get(item, "No item exist so price is 0"))
# Add New Inventory Item: Add "Mango": 60 to a fruit price dictionary.
# Test Data: prices = {"Apple": 120, "Banana": 40}
# Expected Output: {'Apple': 120, 'Banana': 40, 'Mango': 60}
prices = {"Apple": 120, "Banana": 40}
prices["Mango"] = 60
print(prices)

# Update Item Price: Update "Apple" price from 120 to 150.
# Test Data: prices = {"Apple": 120, "Banana": 40}
# Expected Output: {'Apple': 150, 'Banana': 40}
prices = {"Apple": 120, "Banana": 40}
prices["Apple"] = 150
print(prices)

# Remove Discontinued Item:
# Remove "Mouse" from the catalog using pop() and print the removed price.
# Test Data: catalog = {"Laptop": 50000, "Mouse": 500}
# Expected Output: 500 (remaining: {'Laptop': 50000})
catalog = {"Laptop": 50000, "Mouse": 500}
removed_item_info = catalog.pop("Mouse")
print(removed_item_info)

# Check Key Exists: Check if "admin" exists in a user roles dictionary.
# Test Data: roles = {"dev": 2, "qa": 1}, key = "admin"
# Expected Output: False
roles = {"dev": 2, "qa": 1}
key = "admin"
profile = roles.keys()
if key in profile:
    print(True)
else:
    print(False)

# List All Keys & Values: Print all subject names (keys) and marks (values) separately from a marksheet dictionary.
# Test Data: marks = {"Math": 88, "Science": 92}
# Expected Output: ['Math', 'Science'] and [88, 92]


# Total Cart Bill: Calculate the total price of all items in a shopping cart dictionary.
# Test Data: cart = {"Milk": 60, "Bread": 40, "Eggs": 80}
# Expected Output: 180


# Count Number of Entries: Find how many contacts are stored in a phonebook dictionary.
# Test Data: phonebook = {"Rohan": "999", "Priya": "888", "Karan": "777"}
# Expected Output: 3


# Create Dict from Two Lists: Pair a list of employee names with their salaries into a dictionary using zip().
# Test Data: names = ["Amit", "Neha"], salaries = [50000, 60000]
# Expected Output: {'Amit': 50000, 'Neha': 60000}


# Intermediate (11–20)

# Word Frequency Counter: Count how many times each word appears in a support ticket description.
# Test Data: text = "login error login timeout error login"
# Expected Output: {'login': 3, 'error': 2, 'timeout': 1}


# Character Frequency Counter: Count occurrences of each letter in a username (ignoring spaces).
# Test Data: s = "banana"
# Expected Output: {'b': 1, 'a': 3, 'n': 2}


# Merge Two Branch Inventories: Combine two store dictionaries; if a product is in both, the second store's value overwrites the first.
# Test Data: s1 = {"A": 10, "B": 20}, s2 = {"B": 25, "C": 15}
# Expected Output: {'A': 10, 'B': 25, 'C': 15}


# Sum Values of Common Keys: Merge two store inventories by adding stock quantities for shared products.
# Test Data: s1 = {"A": 10, "B": 20}, s2 = {"B": 25, "C": 15}
# Expected Output: {'A': 10, 'B': 45, 'C': 15}


# Find Top Scorer: Find the student name with the highest marks.
# Test Data: scores = {"Riya": 89, "Dev": 95, "Aman": 78}
# Expected Output: Dev


# Filter Passing Students: Keep only students who scored 40 or above using dictionary comprehension.
# Test Data: scores = {"A": 35, "B": 72, "C": 40, "D": 29}
# Expected Output: {'B': 72, 'C': 40}


# Invert Dictionary: Swap keys and values to map employee IDs to names.
# Test Data: emp = {"Alice": 101, "Bob": 102}
# Expected Output: {101: 'Alice', 102: 'Bob'}


# Remove Empty/None Fields: Clean an API response dictionary by removing keys whose value is None or "".
# Test Data: data = {"name": "Sam", "bio": "", "phone": None, "age": 22}
# Expected Output: {'name': 'Sam', 'age': 22}


# Sort Dictionary by Values: Sort a product sales dictionary in descending order of units sold.
# Test Data: sales = {"Phone": 30, "Laptop": 12, "Tablet": 25}
# Expected Output: {'Phone': 30, 'Tablet': 25, 'Laptop': 12}


# Default Values with setdefault(): Ensure "theme" is set to "light" only if the user hasn't chosen one already.
# Test Data: settings = {"lang": "en"}
# Expected Output: {'lang': 'en', 'theme': 'light'}


# Slightly Advanced (21–30)

# Group Users by City: Given a list of (name, city) records, group names into lists under each city key.
# Test Data: records = [("A", "Delhi"), ("B", "Mumbai"), ("C", "Delhi")]
# Expected Output: {'Delhi': ['A', 'C'], 'Mumbai': ['B']}


# Nested Dictionary Access: Retrieve the city of employee "E2" from a nested HR dictionary.
# Test Data: hr = {"E1": {"name": "Adi", "city": "Pune"}, "E2": {"name": "Diya", "city": "Goa"}}
# Expected Output: Goa


# Update Nested Dictionary: Increase the salary of "E1" by 10% inside a nested dictionary.
# Test Data: hr = {"E1": {"name": "Adi", "salary": 50000}}
# Expected Output: {'E1': {'name': 'Adi', 'salary': 55000.0}}


# Group Anagrams: Group words that are anagrams of each other into lists inside a dictionary.
# Test Data: words = ["eat", "tea", "tan", "ate", "nat", "bat"]
# Expected Output: {'aet': ['eat', 'tea', 'ate'], 'ant': ['tan', 'nat'], 'abt': ['bat']}


# Total Revenue from Orders: Given a list of order dicts, calculate total revenue per category.
# Test Data: orders = [{"cat": "Books", "amt": 200}, {"cat": "Tech", "amt": 500}, {"cat": "Books", "amt": 300}]
# Expected Output: {'Books': 500, 'Tech': 500}


# Find Most Frequent Element: Identify the most commonly purchased item from an order history list.
# Test Data: items = ["tea", "coffee", "tea", "juice", "tea", "coffee"]
# Expected Output: tea


# Check Two Dictionaries Have Identical Values (Any Order): Compare two warehouse stock dicts and find keys whose values differ.
# Test Data: w1 = {"A": 5, "B": 10}, w2 = {"A": 5, "B": 12}
# Expected Output: {'B': (10, 12)}


# Flatten Nested Dictionary (1 Level): Convert a nested config dictionary into dot-notation keys.
# Test Data: cfg = {"db": {"host": "localhost", "port": 5432}}
# Expected Output: {'db.host': 'localhost', 'db.port': 5432}


# Map Grades from Marks: Convert student marks into letter grades (A >= 90, B >= 75, C >= 50, else F).
# Test Data: marks = {"A": 92, "B": 78, "C": 45}
# Expected Output: {'A': 'A', 'B': 'B', 'C': 'F'}


# LRU-Style Access Tracker (Simple): Update a product's hit count in a cache dictionary and remove the product with the lowest count.
# Test Data: cache = {"p1": 5, "p2": 2, "p3": 8}
# Expected Output: {'p1': 5, 'p3': 8} (removed p2)
