# Group Elements by Parity (In-Place Rearrange):
# Given a list of integers [3, 8, 5, 12, 7, 4, 1], rearrange the list
# so that all even numbers appear before all odd numbers
# (order within even/odd groups doesn't have to be sorted).
# Expected Output: [8, 12, 4, 3, 5, 7, 1]
# (any order where all evens come first is valid)
nums = [3, 8, 5, 12, 7, 4, 1]
even_lst = []
odd_lst = []

for num in nums:
    if num % 2 == 0:
        even_lst.append(num)
    else:
        odd_lst.append(num)

result = even_lst + odd_lst
print(result)


# Find All Duplicates: Given [4, 3, 2, 7, 8, 2, 3, 1], return a list containing every number that appears more than once (without repeating the duplicates in your output).
# Expected Output: [2, 3]
nums = [4, 3, 2, 7, 8, 2, 3, 1]
seen = set()
duplicate = []
for num in nums:
    if num in seen and num not in duplicate:
        duplicate.append(num)
    seen.add(num)

print(f"Duplicate nums are : {duplicate}")

# Merge Alternating Elements: Given two lists of possibly different lengths,
#  a = [1, 3, 5] and b = [2, 4, 6, 8, 10],
#  combine them by taking one element from each list in turn, then
# appending any leftovers.
# Expected Output: [1, 2, 3, 4, 5, 6, 8, 10]
a = [1, 3, 5]
b = [2, 4, 6, 8, 10]


# Replace Each Element with the Next Greatest: For each element in [17, 18, 5, 4, 6, 1], replace it with the greatest element among the elements to its right, and replace the last element with -1.
# Expected Output: [18, 6, 6, 6, 1, -1]


# Split List at First Negative: Given [10, 20, 5, -3, 8, 12, -1], split the list into two parts at the first negative number: one list with everything before it, and one list starting from that negative number to the end.
# Expected Output: [10, 20, 5] and [-3, 8, 12, -1]
