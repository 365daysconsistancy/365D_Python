# Part 3: Tuples (tuple) — 30 Practice Questions

# Basics (1–10)

# GPS Coordinates: Store latitude and longitude in a tuple and print both using indexing.
# Test Data: coord = (28.6139, 77.2090)
# Expected Output: 28.6139 and 77.209
# Single-Element Tuple: Create a tuple containing only one server port 8080 and print its type().
# Test Data: port = (8080,)
# Expected Output: <class 'tuple'>
# Negative Indexing: Get the last status code from a log tuple without using len().
# Test Data: statuses = (200, 201, 404, 500)
# Expected Output: 500
# Slicing Time Slots: Extract the middle three time slots from a daily schedule tuple.
# Test Data: slots = ("9AM", "10AM", "11AM", "12PM", "1PM")
# Expected Output: ('10AM', '11AM', '12PM')
# Unpack RGB Color: Unpack an RGB tuple into three separate variables r, g, b.
# Test Data: color = (255, 128, 0)
# Expected Output: r=255, g=128, b=0
# Concatenate Tuples: Combine two fixed shift rosters into one tuple.
# Test Data: morning = ("A", "B"), evening = ("C", "D")
# Expected Output: ('A', 'B', 'C', 'D')
# Repeat Default Value: Create a tuple of 4 default "OFF" switch states using *.
# Test Data: state = ("OFF",)
# Expected Output: ('OFF', 'OFF', 'OFF', 'OFF')
# Check Availability: Check if "WiFi" is present in a hotel's amenities tuple.
# Test Data: amenities = ("Pool", "WiFi", "Gym")
# Expected Output: True
# Count Rating Occurrences: Count how many times a 5-star rating appears in a tuple.
# Test Data: ratings = (5, 4, 5, 3, 5, 4)
# Expected Output: 3
# Find First Occurrence: Find the index of the first "FAIL" result in a test suite tuple.
# Test Data: results = ("PASS", "PASS", "FAIL", "PASS", "FAIL")
# Expected Output: 2

# Intermediate (11–20)

# Swap Two Variables: Swap the values of price_a and price_b in one line using tuple packing/unpacking.
# Test Data: price_a = 100, price_b = 250
# Expected Output: price_a=250, price_b=100
# Extended Unpacking (*): Extract the first winner, last place, and all middle runners from a race tuple.
# Test Data: runners = ("Gold", "S1", "S2", "S3", "Last")
# Expected Output: first='Gold', middle=['S1', 'S2', 'S3'], last='Last'
# Modify Immutable Tuple: Update "Tue" to "Tuesday" in a tuple by converting to a list and back.
# Test Data: days = ("Mon", "Tue", "Wed")
# Expected Output: ('Mon', 'Tuesday', 'Wed')
# Remove Element from Tuple: Remove "beta" from a release channel tuple.
# Test Data: channels = ("alpha", "beta", "stable")
# Expected Output: ('alpha', 'stable')
# Reverse a Tuple: Reverse a sequence of checkpoint IDs.
# Test Data: checkpoints = (1, 2, 3, 4, 5)
# Expected Output: (5, 4, 3, 2, 1)
# Max, Min & Avg Sensor Reading: Find the max, min, and average of a temperature tuple.
# Test Data: readings = (22, 25, 28, 21, 24)
# Expected Output: Max: 28, Min: 21, Avg: 24.0
# Convert List of Pairs to Dict: Convert a tuple of (key, value) config pairs into a dictionary.
# Test Data: pairs = (("host", "127.0.0.1"), ("port", 8000))
# Expected Output: {'host': '127.0.0.1', 'port': 8000}
# Check All Elements Identical: Verify whether all sensors reported the same status code.
# Test Data: codes = (200, 200, 200, 200)
# Expected Output: True
# Tuples as Dictionary Keys: Map (row, col) chessboard coordinates to piece names.
# Test Data: board = {(0, 0): "Rook", (0, 1): "Knight"}, lookup (0, 1)
# Expected Output: Knight
# Multiply All Elements: Calculate the product of all numbers in a dimension tuple (length, width, height).
# Test Data: dims = (3, 4, 5)
# Expected Output: 60

# Slightly Advanced (21–30)

# Sort Flights by Price: Given a list of (flight_id, price) tuples, sort them from cheapest to most expensive.
# Test Data: flights = [("AI101", 4500), ("6E202", 3200), ("UK303", 5100)]
# Expected Output: [('6E202', 3200), ('AI101', 4500), ('UK303', 5100)]
# Sort by Multiple Criteria: Sort students by marks descending, and break ties by name ascending.
# Test Data: students = [("Zara", 85), ("Amit", 90), ("Bob", 85)]
# Expected Output: [('Amit', 90), ('Bob', 85), ('Zara', 85)]
# Unzip List of Tuples: Split a list of (product, qty) order tuples into two separate tuples: products and qtys.
# Test Data: orders = [("Pen", 5), ("Book", 2), ("Bag", 1)]
# Expected Output: ('Pen', 'Book', 'Bag') and (5, 2, 1)
# Replace Last Value in Each Tuple: In a list of (id, old_status) tuples, replace every status with "DONE".
# Test Data: tasks = [(1, "OPEN"), (2, "OPEN"), (3, "PENDING")]
# Expected Output: [(1, 'DONE'), (2, 'DONE'), (3, 'DONE')]
# Filter Tuples by Condition: Remove any empty tuple () from a batch of API result tuples.
# Test Data: batch = [(1, 2), (), (3, 4), (), (5,)]
# Expected Output: [(1, 2), (3, 4), (5,)]
# Tuple Element-wise Addition: Add two 3D vectors represented as tuples.
# Test Data: v1 = (1, 2, 3), v2 = (4, 5, 6)
# Expected Output: (5, 7, 9)
# Find Tuple with Maximum Sum: Given a list of coordinate tuples, return the tuple with the largest sum of its elements.
# Test Data: pts = [(1, 2), (5, 1), (3, 4), (2, 2)]
# Expected Output: (3, 4)
# Convert Nested Tuple to Dictionary: Transform a tuple of (student, (math, eng)) into a dict mapping student to their average score.
# Test Data: data = (("Ali", (80, 90)), ("Bea", (70, 80)))
# Expected Output: {'Ali': 85.0, 'Bea': 75.0}
# Compare Version Tuples: Check if software version (2, 1, 5) is newer than (2, 1, 3) using direct tuple comparison.
# Test Data: v_new = (2, 1, 5), v_old = (2, 1, 3)
# Expected Output: True
# Use namedtuple for Records: Create a Book namedtuple with fields title, author, and price, instantiate one book, and print its title and price.
# Test Data: ("Clean Code", "Robert Martin", 450)
# Expected Output: Clean Code - 450
