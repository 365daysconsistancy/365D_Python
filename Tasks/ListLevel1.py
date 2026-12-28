# Level 1: Beginner (Creation, Indexing, Slicing & Basic Methods)
# 1. Create and Print: Create a list of 5 numbers [10, 20, 30, 40, 50]
# and print it.
# Expected Output: [10, 20, 30, 40, 50]
l1 = [10, 20, 30, 40, 50]
print(l1)


# 2. Access Elements: Given fruits = ["apple", "banana", "cherry", "mango"],
#  print the first and last elements.
# Expected Output: apple and mango
fruits = ["apple", "banana", "cherry", "mango"]
print(fruits[0], 'and', fruits[-1])

# 3. Modify an Element: Given nums = [1, 2, 99, 4],
# change 99 to 3 and print the list.
# Expected Output: [1, 2, 3, 4]

nums = [1, 2, 99, 4]
# 4. get index value of 99 and the replace that value with 3
nums[nums.index(99)] = 3
print(nums)


# 5. Length of a List:
# Find the total number of elements
# in colors = ["red", "green", "blue", "yellow"].
# Expected Output: 4

colors = ["red", "green", "blue", "yellow"]
print(f"Length of colors list is {len(colors)}")

# 6. Append an Item: Start with items = [1, 2, 3] and append 4 to the end.
# Expected Output: [1, 2, 3, 4]
items = [1, 2, 3]
print(f"Before appending number :  {items}")
items.append(4)
print(f"After appending number :  {items}")

# 7. Insert at Index: Given a = [10, 30, 40], insert 20 at index 1.
# Expected Output: [10, 20, 30, 40]
a = [10, 30, 40]
for index, n in enumerate(a):
    print(index, n)

print("After inserting 20 at index 1")
a.insert(1, 20)

for index, n in enumerate(a):
    print(index, n)


# 8. Remove by Value: Given a = ["cat", "dog", "bird"], remove "dog".
# Expected Output: ['cat', 'bird']
a = ["cat", "dog", "bird"]
print(f"Before removing item : {a}")
a.remove("dog")
print(f"After removing item : {a}")

# 9. Remove by Index: Given a = [5, 10, 15, 20],
# remove and print the element at index 2 using pop().
# Expected Output: 15 (and list becomes [5, 10, 20])
a = [5, 10, 15, 20]

print(f"Before removing item : {a}")
removed_item = a.pop(2)
print(f"After removing item : {a} and removed items value is {removed_item}")


# 10. Basic Slicing: Given nums = [0, 1, 2, 3, 4, 5, 6]
# print the slice from index 2 to 5.
# Expected Output: [2, 3, 4]
nums = [0, 1, 2, 3, 4, 5, 6]
print(nums[2:5])

# 11. Reverse a List (Slicing): Given a = [1, 2, 3, 4, 5], print it in reverse order using slicing.
# Expected Output: [5, 4, 3, 2, 1]
a = [1, 2, 3, 4, 5]
a.reverse()
print(a)

# 12. Check Membership: Check if 25 exists in nums = [10, 20, 25, 30]
# and print True or False.
# Expected Output: True
nums = [10, 20, 25, 30]
status = False
for num in nums:
    if num == 25:
        status = True
        break
    else:
        status = False

print(status)

# 13. Concatenate Two Lists: Combine a = [1, 2] and b = [3, 4] into a single list.
# Expected Output: [1, 2, 3, 4]
a = [1, 2]
b = [3, 4]

for i in b:
    a.append(i)

print(a)


# 14. Count Occurrences: Count how many times 2 appears in given list
# a = [1, 2, 3, 2, 4, 2, 5].
# Expected Output: 3
a = [1, 2, 3, 2, 4, 2, 5]
count = 0
for num in a:
    if num == 2:
        count += 1
print(f"2 comes in list is : {count}")

# 15. Find Index: Find the index of "cherry"
#  in f = ["apple", "banana", "cherry", "date"].
# Expected Output: 2
f = ["apple", "banana", "cherry", "date"]
print(f.index("cherry"))


# 16. Sort Ascending & Descending:
# Sort nums = [5, 1, 4, 2, 3] in ascending order,
# then descending order.
# Expected Output: [1, 2, 3, 4, 5] and [5, 4, 3, 2, 1]
nums = [5, 1, 4, 2, 3]
print(f"Before sorting : {nums}")
nums.sort()
print(f"After sorting : {nums}")
nums.reverse()
print(f"After sorting : {nums}")
