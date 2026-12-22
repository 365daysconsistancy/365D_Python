# 20 Practice Questions on Variables & Data Types

# Conceptual & Output Questions (1–10)

# What will print(type(10 / 2)) output?
print(type(10 / 2))  # Output: <class 'float'>

# What is the difference between x = "5" and x = 5?
# x = "5" creates a string variable, while x = 5 creates an integer variable.

# What is the difference between a list and a tuple?
# A list is mutable (can be changed), while a tuple is immutable (cannot be changed).


# What happens if you try to store duplicate values inside a set like {1, 2, 2, 3}?
# The set will only store unique values, so it will become {1, 2, 3}.

# What data type is x = (5) vs. y = (5,)?
# x = (5) creates an integer variable, while y = (5,) creates a tuple variable.

# What will bool(0), bool(""), and bool("False") each evaluate to?
print(bool(0))        # Output: False
print(bool(""))       # Output: False
print(bool("False"))  # Output: True

# What data type does None belong to?
print(type(None))  # Output: <class 'NoneType'>

# Why does Python raise a TypeError when you run "Age: " + 20?
# Because you cannot concatenate a string and an integer directly.

# What is the difference between set and frozenset?
# A set is mutable (can be changed), while a frozenset is immutable (cannot be changed).

# **********************************************************************
# Coding Questions (11–20)
# 11. Create variables for your name (str), age (int), GPA (float), and
# whether you like coding (bool). Print each value alongside its type().
name = "John Doe"
age = 25
gpa = 8.8
likes_coding = True

print(f"Name is {name} and it's type is {type(name)}")
print(f"Age is {age} and it's type is {type(age)}")
print(f"GPA is {gpa} and it's type is {type(gpa)}")
print(
    f"Coding like ot not ? {likes_coding} and it's data type is {type(likes_coding)}")

# 12. Assign the values 10, 20, and 30 to three variables a, b, and c
# in a single line, then print their sum.
a, b, c = 10, 20, 30
sum = a+b+c
print(f"Numbers are {a}, {b}, {c} and their sum is {sum}")

# 13. Given num_str = "45.8", convert it to a float
# and then to an int.
# Print both results and note what happens to the decimal part.
num_str = "45.8"
print(f"String number is {num_str} and it's type is {type(num_str)}")
float_num = float(num_str)
print(f"Float number is {float_num} and it's type is {type(float_num)}")
int_num = int(float_num)
print(f"Int number is {int_num} and it's type is {type(int_num)}")

# 14. Create a complex number z = 3 + 4j
# and print its real part (z.real) and imaginary part (z.imag).
z = 3+4j
print(f"Real part of {z} is", z.real)
print(f"Imagenary part of {z} is", z.imag)

# 15. Create a list of 4 favorite fruits,
# change the second fruit to "mango",
#  and print the updated list.
fruits = ["Apple", "Banana", "Orange", "Pineapple"]
print("Fruits in list are ", fruits)
fruits[1] = "Mango"
print("New fruits in list are ", fruits)

# 16. Create a tuple of 3 colors.
# Try changing the first element in code to see what error Python raises.
# tpl = (1, 3, 5, 7)
# tpl[0] = 11
# output error : "TypeError: 'tuple' object does not support item assignment"

# 17. Given nums = [1, 2, 2, 3, 4, 4, 5],
# convert it into a set to remove duplicates
#  and print the result.
nums = [1, 2, 2, 3, 4, 4, 5]
print(f"Numbers value {nums} and it's data type is {type(nums)}")
new_nums = set(nums)
print(f"New numbers value {nums} and it's data type is {type(new_nums)}")


# 18. Create a dict representing a book with keys "title", "author", and "year". Print only the "author" value.
book_details = {"title": "ILMI",
                "Author": "Tom Scott",
                "year": 2010
                }

print(book_details)

# 19. Convert range(1, 6) into a list and print it.
lst_1 = []
for i in range(1, 6):
    lst_1.append(i)

print(lst_1)


# 20. Take a number as input from the user,
# convert it to an int, double it,
# and print the result using an f-string (e.g., f"Double is {result}").
input_data = "125"
int_number = int(input_data)
print(
    f"Interger value of {int_number} and it's data type is {type(int_number)}")
