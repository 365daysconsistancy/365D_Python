# Level 2: Intermediate (Loops, Logic & Filtering)

# 1. Sum Without sum():
# Find the sum of all numbers in [4, 7, 2, 9, 3] using a loop.
# Expected Output: 25
nums = [4, 7, 2, 9, 3]
sum = 0
for num in nums:
    sum = sum + num

print(f"Sum of all nums in {nums} is {sum}")

# 2. Product of Elements: Find the product of all numbers in [2, 3, 4, 5].
# Expected Output: 120
nums = [2, 3, 4, 5]
product = 1
for num in nums:
    product = product * num

print(f"Products of all nums in {nums} is {product}")

# 3. Max & Min Without Built-ins:
# Find the largest and smallest numbers in [12, 5, 29, 3, 18] using a loop.
# Expected Output: Max: 29, Min: 3
nums = [12, 5, 29, 3, 18]
max = min = nums[0]

for num in nums[1:]:
    if num > max:
        max = num
    if num < min:
        min = num


print(max, min)


# 4. Separate Even and Odd: Split [1, 2, 3, 4, 5, 6, 7, 8] into two lists: even and odd.
# Expected Output: Even: [2, 4, 6, 8], Odd: [1, 3, 5, 7]
nums = [1, 2, 3, 4, 5, 6, 7, 8]
even_lst = []
odd_lst = []
for num in nums:
    if num % 2 == 0:
        even_lst.append(num)
    else:
        odd_lst.append(num)

print(f"Entire list is {nums}")
print(f"Even number list is {even_lst}")
print(f"Odd number list is {odd_lst}")

# 5. Remove Duplicates (Order Preserved):
# Given [1, 2, 2, 3, 4, 3, 5], return a new list without duplicates.
# Expected Output: [1, 2, 3, 4, 5]

nums = [1, 2, 2, 3, 4, 3, 5]
new_lst = []

for num in nums:
    if num in new_lst:
        continue
    else:
        new_lst.append(num)

print(nums)
print(new_lst)

nums1 = [1, 2, 2, 3, 4, 3, 5]
new_lst1 = []
for num in nums1:
    if num not in new_lst1:
        new_lst1.append(num)

print(nums1)
print(new_lst1)

# 6. Second Largest Element:
# Find the second largest unique number in [10, 20, 4, 45, 99, 45].
# Expected Output: 45
nums = [10, 20, 4, 45, 99, 45]
unique = []

for num in nums:
    if num not in unique:
        unique.append(num)

unique.sort()
op = unique[-2]
print(f"Second largest num in {nums} is {op}")


# 7. Count Positives & Negatives:
# Given [-3, 5, -1, 0, 8, -2]
#  count positive, negative, and zero values.
# Expected Output: Positive: 2, Negative: 3, Zero: 1
nums = [-3, 5, -1, 0, 8, -2]
positive_count = negative_count = zero_count = 0
for num in nums:
    if num > 0:
        positive_count += 1
    elif num < 0:
        negative_count += 1
    else:
        zero_count += 1

print(
    f"Positive: {positive_count}, Negative: {negative_count}, Zero: {zero_count}")


# 8. Square Every Element:
# Create a new list containing the square of each number in [1, 2, 3, 4, 5].
# Expected Output: [1, 4, 9, 16, 25]
nums = [1, 2, 3, 4, 5]
eop = [num**2 for num in nums]
print(eop)

# 9. Remove All Occurrences:
# Remove every occurrence of 2 from [1, 2, 3, 2, 4, 2, 5].
# Expected Output: [1, 3, 4, 5]
nums = [1, 2, 3, 2, 4, 2, 5]
for num in nums:
    if num == 2:
        nums.remove(2)
print(nums)

# 10. Check if Sorted:
# Check if [1, 3, 5, 7, 9] is sorted in ascending order.
# Expected Output: True
num1 = [1, 3, 5, 7, 9]

# 11. Common Elements:
# Find common elements between a = [1, 2, 3, 4] and b = [3, 4, 5, 6].
# Expected Output: [3, 4]
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
common_num = []

for num in a:
    if num in b:
        common_num.append(num)

print(f"Common numbes in both {a} and {b} are {common_num}")


# 12. Difference of Two Lists:
# Find elements in a = [1, 2, 3, 4] that are not in b = [3, 4, 5, 6].
# Expected Output: [1, 2]
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
diff_num = []

for num in a:
    if num not in b:
        diff_num.append(num)

print(f"Different numbes in both {a} and {b} are {diff_num}")


# 13. Swap First and Last:
# Swap the first and last elements of [10, 20, 30, 40, 50].
# Expected Output: [50, 20, 30, 40, 10]

nums = [10, 20, 30, 40, 50]
print(f"Before swap first and last numbers : {nums}")
temp = nums[0]
nums[0] = nums[-1]
nums[-1] = temp
print(f"After swap first and last numbers : {nums}")

# 14. Filter Strings by Length:
# From ["hi", "hello", "cat", "python", "a"]
# keep only strings with length >= 4.
# Expected Output: ['hello', 'python']
words = ["hi", "hello", "cat", "python", "a"]
words_with_more_len = []

for word in words:
    if len(word) >= 4:
        words_with_more_len.append(word)

print(words_with_more_len)


# 15. Remove Empty Strings:
# Remove all "" from ["apple", "", "banana", "", "cherry"].
# Expected Output: ['apple', 'banana', 'cherry']
lst = ["apple", "", "banana", "", "cherry"]
new_lst = []
for word in lst:
    if len(word) != 0:
        new_lst.append(word)

print(lst)
print(new_lst)


# 16. Cumulative Sum:
# Given [1, 2, 3, 4], compute its running (cumulative) sum.
# Expected Output: [1, 3, 6, 10]

nums = [1, 2, 3, 4]
eop = []
running_count = 0

for num in nums:
    running_count += num
    eop.append(running_count)
print(f"Cumulative sum list : {eop}")


# 17. Element-wise Addition:
# Add corresponding elements of a = [1, 2, 3] and b = [4, 5, 6].
# Expected Output: [5, 7, 9]
a = [1, 2, 3]
b = [4, 5, 6]
c = [7, 8, 9]

result = [x+y for x, y in zip(a, b)]
print(result)

# altername solution
# for x, y, z in zip(a, b, c):
#     print(x, y, z)


# 18. Rotate List Left by 1: Rotate [1, 2, 3, 4, 5] left by 1 position.
# Expected Output: [2, 3, 4, 5, 1]
nums = [1, 2, 3, 4, 5]
rotation = nums[1:] + nums[:1]
print(rotation)

# print([1, 2, 3] + [4, 5, 6])

# 19. Check Palindrome List:
# Check if [1, 2, 3, 2, 1] reads the same forwards and backwards.
# Expected Output: True
nums = [1, 2, 3, 2, 1]
print(nums == nums[::-1])


# 20. Frequency Dictionary from List:
# Count occurrences of each element in ["a", "b", "a", "c", "b", "a"].
# Expected Output: {'a': 3, 'b': 2, 'c': 1}
items = ["a", "b", "a", "c", "b", "a"]
freq = {}
for item in items:
    freq[item] = freq.get(item, 0) + 1

print(freq)
