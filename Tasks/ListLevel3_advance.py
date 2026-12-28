# Level 3: Advanced (Nested Lists, Comprehensions & Algorithms)
# List Comprehension Filter:
# Use a single list comprehension to extract all multiples of 3 from 1 to 20.
# Expected Output: [3, 6, 9, 12, 15, 18]

result = [num for num in range(1, 21) if num % 3 == 0]
print(f"All multiples of 3 from 1 to 20 : {result}")


# Flatten a 2D List: Convert [[1, 2], [3, 4], [5, 6]] into a single 1D list.
# Expected Output: [1, 2, 3, 4, 5, 6]
nums = [[1, 2], [3, 4], [5, 6]]
result = [num for lst in nums for num in lst]
print(result)


# Rotate List Right by K:
# Rotate [1, 2, 3, 4, 5] right by k = 2 positions.
# Expected Output: [4, 5, 1, 2, 3]
nums = [1, 2, 3, 4, 5]
k = 2


def rotateListRightByKth(lst, k):
    result = lst[len(lst)-k:] + lst[:len(lst)-k]
    print(result)


rotateListRightByKth(nums, k)

# Move Zeros to End:
# Move all 0s in [0, 1, 0, 3, 12] to the end
# while keeping the order of non-zero elements.
# Expected Output: [1, 3, 12, 0, 0]
lst = [0, 1, 0, 3, 12]

non_zero = [num for num in lst if num != 0]
zero_lst = [0] * lst.count(0)
result = non_zero + zero_lst
print(result)


# Find Missing Number:
# Given n = 5 and [1, 2, 4, 5] containing numbers from 1 to n, find the missing number.
# Expected Output: 3
n = 5
nums = [1, 2, 4, 5]
result = [num for num in range(1, n) if num not in nums]
print(result)

# Pairs With Target Sum:
# Find all unique pairs in [2, 4, 3, 5, 7, 8, 9] whose sum equals 7.
# Expected Output: [(2, 5), (4, 3)]
nums = [2, 4, 3, 5, 7, 8, 9]
i = 0
j = i + 1
lst = []
for num1 in nums[i:len(nums)-1]:
    for num2 in nums[j:len(nums)-1]:
        if (num1 + num2 == 7):
            if num1 > num2:
                lst.append((num2, num1))
            else:
                lst.append((num1, num2))

print(lst)

target_sum = 7
seen = set()
pairs = []

for n in nums:
    complement = target_sum - n
    if complement in seen:
        pairs.append((complement, n))
    seen.add(n)

print(pairs)

# Transpose a Matrix: Transpose [[1, 2, 3], [4, 5, 6]].
# Expected Output: [[1, 4], [2, 5], [3, 6]]
matrix = [[1, 2, 3], [4, 5, 6]]
result = [[i, j]for i, j in zip(matrix[0], matrix[1])]
print(result)

# Sum of Matrix Diagonals:
# Given [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
# find the sum of the main diagonal (1 + 5 + 9).
# Expected Output: 15
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

diagonal_sum = sum(matrix[i][i] for i in range(len(matrix)))
print(diagonal_sum)


# Chunk a List:
# split [1, 2, 3, 4, 5, 6, 7] into chunks of size 3.
# Expected Output: [[1, 2, 3], [4, 5, 6], [7]]
nums = [1, 2, 3, 4, 5, 6, 7]
chunk_size = 3
result = [nums[i:i + chunk_size] for i in range(0, len(nums), chunk_size)]
print(result)


# Merge Two Sorted Lists:
# Merge a = [1, 3, 5] and b = [2, 4, 6] into one sorted list
# without using sort().
# Expected Output: [1, 2, 3, 4, 5, 6]
print("Merge Two Sorted Lists: without using sort()")
a = [1, 3, 5]
b = [2, 4, 6]
merged_lst = []
i = j = 0
while i < len(a) and j < len(b):
    if a[i] < b[j]:
        merged_lst.append(a[i])
        i += 1
    else:
        merged_lst.append(b[j])
        j += 1

merged_lst.extend(a[i:])
merged_lst.extend(b[j:])
print(merged_lst)
# Find Leaders in a List:
# Print elements that are greater than all elements to their right in
#  [16, 17, 4, 3, 5, 2].
# Expected Output: [17, 5, 2]
nums = [16, 17, 4, 3, 5, 2]
leaders = []
max_from_right = float('-inf')
print(f"Max from right inital value : {max_from_right}")
for n in reversed(nums):
    if n > max_from_right:
        leaders.append(n)
        max_from_right = n

leaders.reverse()
print(leaders)

# Sort List of Tuples by Second Value:
# Sort [("a", 3), ("b", 1), ("c", 2)] based on the integer value.
# Expected Output: [('b', 1), ('c', 2), ('a', 3)]

items = [("a", 3), ("b", 1), ("c", 2)]
sorted_items = sorted(items, key=lambda x: x[1])
print(sorted_items)

# Longest Consecutive Sequence:
# Find the length of the longest consecutive integer sequence in [100, 4, 200, 1, 3, 2].
# Expected Output: 4 (sequence: 1, 2, 3, 4)


# Deep Flatten a Nested List: Flatten an arbitrarily nested list [1, [2, [3, 4], 5], 6] using recursion.
# Expected Output: [1, 2, 3, 4, 5, 6]


# Kadane's Algorithm (Max Subarray Sum): Find the maximum possible sum of a contiguous subarray in [-2, 1, -3, 4, -1, 2, 1, -5, 4].
# Expected Output: 6 (subarray: [4, -1, 2, 1])
