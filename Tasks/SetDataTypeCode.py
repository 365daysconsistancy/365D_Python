# Part 1: Sets (set) — 30 Practice Questions

# Basics (1–10)

# Unique Visitor IDs:
# '''A website logs visitor IDs during a session, including repeat visits.
# Extract only the unique visitor IDs.'''
# Test Data: visitors = [101, 102, 101, 103, 104, 102]
# Expected Output: {101, 102, 103, 104}
visitors = [101, 102, 101, 103, 104, 102]


set_data = set(visitors)
print(
    f"Unique data using set() : {set_data} and it's type is {type(set_data)}")
list_data = list(set_data)
print(
    f"SET to LIST : {list_data} and it's type is {type(list_data)}")


# Add New Tag: A blog post has a set of tags. Add "python" to the set.
# Test Data: tags = {"coding", "tutorial"}
# Expected Output: {'coding', 'tutorial', 'python'}
tags = {"coding", "tutorial"}
print(f"Before adding new tag in set : {tags}")
tags.add("python")
print(f"After adding 'python' as ne tag in set : {tags}")

# Add Multiple Skills: A job seeker learns two new skills from a list.
# Add them all to their profile skill set at once.
# Test Data: skills = {"SQL", "Excel"}, new_skills = ["Python", "Git"]
# Expected Output: {'SQL', 'Excel', 'Python', 'Git'}
skills = {"SQL", "Excel"}
new_skills = ["Python", "Git"]

for ns in new_skills:
    skills.add(ns)

print(skills)

# Remove Unsubscribed Email:
# Remove a specific email safely so the program does not crash
# if the email is already absent.
# Test Data: emails = {"a@mail.com", "b@mail.com"}, target = "c@mail.com"
# Expected Output: {'a@mail.com', 'b@mail.com'} (no error)
emails = {"a@mail.com", "b@mail.com"}
target = "c@mail.com"
print(emails.discard(target))
print(emails)

# Remove Required Item:
# Delete a banned username from an active set using remove().
# Test Data: users = {"ram", "sita", "spam_bot"}, banned = "spam_bot"
# Expected Output: {'ram', 'sita'}
users = {"ram", "sita", "spam_bot"}
banned = "spam_bot"
print(users.remove(banned))
print(users)


# Check Blacklisted IP:
# Verify whether an incoming IP address is in the firewall's blocked set.
# Test Data: blocked = {"192.168.1.5", "10.0.0.2"}, ip = "192.168.1.5"
# Expected Output: True
blocked = {"192.168.1.5", "10.0.0.2"}
ip = "192.168.1.5"

if ip in blocked:
    print(True)
else:
    print(False)


# Count Unique Products Sold:
# Count how many distinct products were sold today.
# Test Data: sold = ["pen", "book", "pen", "bag", "book"]
# Expected Output: 3
sold = ["pen", "book", "pen", "bag", "book"]
unique = set(sold)
unique_list = list(unique)

print(len(unique_list))
print(len(set(sold)))


# Clear Temporary Cache: Empty a set storing temporary session tokens.
# Test Data: tokens = {"t1", "t2", "t3"}
# Expected Output: set()
tokens = {"t1", "t2", "t3"}
empty = tokens.clear()
print(empty)

# Empty Set Creation:
# Create an empty set (not a dictionary) and print its type.
# Test Data: (none)
# Expected Output: <class 'set'>
data = set()
print(type(data))

# Pop Random Ticket:
# Remove and return one arbitrary ticket ID from a pending set.
# Test Data: tickets = {"T101", "T102", "T103"}
# Expected Output: One ticket string removed (e.g., "T101"), remaining set length is 2.
tickets = {"T101", "T102", "T103"}
random_ticket = tickets.pop()
print(random_ticket)

########################## Intermediate (11–20) #################

# All Registered Attendees (Union): Combine attendees from Morning and Evening webinar sessions into one unique list.
# Test Data: morning = {"A", "B", "C"}, evening = {"C", "D", "E"}
# Expected Output: {'A', 'B', 'C', 'D', 'E'}


# Mutual Friends (Intersection): Find mutual friends between two social media users.
# Test Data: user1 = {"Ankit", "Riya", "Kabir"}, user2 = {"Riya", "Neha", "Kabir"}
# Expected Output: {'Riya', 'Kabir'}


# Exclusive Subscribers (Difference): Find users subscribed to Platform A but not Platform B.
# Test Data: a = {"u1", "u2", "u3"}, b = {"u2", "u4"}
# Expected Output: {'u1', 'u3'}


# Non-Overlapping Courses (Symmetric Difference): Find courses offered by only one of two colleges (not both).
# Test Data: c1 = {"Math", "Physics", "Art"}, c2 = {"Physics", "Bio", "Art"}
# Expected Output: {'Math', 'Bio'}


# Check Prerequisites Met (Subset): Check if a student's completed courses satisfy all required prerequisites.
# Test Data: required = {"CS101", "Math101"}, completed = {"CS101", "Math101", "Eng101"}
# Expected Output: True


# Admin Permission Check (Superset): Verify if a user's permission set contains all admin rights.
# Test Data: user_perms = {"read", "write", "delete"}, admin_req = {"read", "delete"}
# Expected Output: True


# Conflict Check (Disjoint): Check if two project teams have zero overlapping members.
# Test Data: team_a = {"Dev", "Raj"}, team_b = {"Maya", "Zoya"}
# Expected Output: True


# Missing Roll Numbers: Given a class roll range 1 to 6, find which roll numbers are absent today.
# Test Data: all_rolls = {1, 2, 3, 4, 5, 6}, present = {1, 3, 4, 6}
# Expected Output: {2, 5}


# Unique Characters in Password: Check how many unique characters exist in a password string.
# Test Data: password = "pass1234"
# Expected Output: 7


# Remove Duplicate Words in Sentence: Clean a chat message by printing its unique words (case-insensitive).
# Test Data: msg = "Hello hello world Python world"
# Expected Output: {'hello', 'world', 'python'}


# Slightly Advanced (21–30)

# Common Skills Across 3 Candidates: Find skills shared by all three job applicants.
# Test Data: s1 = {"Python", "SQL", "AWS"}, s2 = {"Python", "SQL", "Java"}, s3 = {"SQL", "Python", "Docker"}
# Expected Output: {'Python', 'SQL'}


# Immutable Config Flags (frozenset): Store system read-only roles in a frozenset and use it as a key in a dictionary mapping to access level.
# Test Data: roles = frozenset(["viewer", "guest"])
# Expected Output: {frozenset({'viewer', 'guest'}): 'read-only'}


# Detect Duplicate Transaction IDs: Given a stream of transaction IDs, return only the IDs that appeared more than once.
# Test Data: txns = ["T1", "T2", "T1", "T3", "T2", "T4"]
# Expected Output: {'T1', 'T2'}


# Set Comprehension Filter: From a set of sensor temperatures, build a new set of only readings above 35.
# Test Data: temps = {28, 36, 33, 41, 39, 30}
# Expected Output: {36, 41, 39}


# Check If String Is a Pangram: Determine if a sentence contains all 26 letters of the English alphabet.
# Test Data: s = "The quick brown fox jumps over the lazy dog"
# Expected Output: True


# Update Inventory In-Place (intersection_update): Keep only in-stock items from the user's wishlist by modifying the wishlist set in place.
# Test Data: wishlist = {"Shoes", "Hat", "Watch"}, in_stock = {"Hat", "Bag", "Watch"}
# Expected Output: {'Hat', 'Watch'}


# Drop Out-of-Stock Items (difference_update): Remove all discontinued products from the active catalog set in place.
# Test Data: catalog = {"P1", "P2", "P3"}, discontinued = {"P2"}
# Expected Output: {'P1', 'P3'}


# Find First Repeating Element: Given a list of error codes, find the first code that repeats as you scan left to right.
# Test Data: codes = [404, 500, 200, 500, 404]
# Expected Output: 500


# Unique Vowels Used: Identify which vowels appear in a given product name.
# Test Data: product = "Refrigerator"
# Expected Output: {'e', 'i', 'a', 'o'}


# Pairs Summing to Target Budget: Using a set for fast lookup, find unique pairs of item prices that add up to a target voucher value.
# Test Data: prices = [200, 500, 300, 700, 800], target = 1000
# Expected Output: {(300, 700), (200, 800)}
