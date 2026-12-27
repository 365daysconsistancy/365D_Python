# Conditions (if / elif / else)
# Q1. Write a program to check whether a given number is positive or negative.
# Q6. Check whether a given number is positive, negative, or zero.
def checkSignOfNumber(num):
    if num > 0:
        print(f"{num} is positive number.")
    elif num < 0:
        print(f"{num} is negative number")
    else:
        print(f"{num} is neither positive nor negative...!")


# checkSignOfNumber(5)


# Q2. Ask the user for a number and check if it is even or odd.

def checkEvenOrOdd(num):
    if num % 2 == 0:
        print(f"{num} is even number...!")
    else:
        print(f"{num} is odd number...!")


# Q3. Ask the user for their age
# and check if they are eligible to drive (18 or older).

def driveElegibility(age):
    if age >= 18:
        print(f"User is {age} year old and can drive...!")
    else:
        print(f"User is {age} year old and can not drive...!")


# driveElegibility(18)
# driveElegibility(17)
# driveElegibility(19)

# Q4. Take two numbers from the user and print the greater one.
def getHighestNumber(num1, num2):
    if num1 > num2:
        print(f"{num1} is greater than {num2}.")
    elif num2 > num1:
        print(f"{num2} is greater than {num1}.")
    else:
        print(f"{num1} and {num2} are equal.")


# getHighestNumber(3, 4)
# getHighestNumber(33, 4)
# getHighestNumber(4, 4)


# Q5. Check whether a given number is divisible by 5.
def checkDivisibilityByNumber(num, divider):
    if num % divider == 0:
        print(f"{num} is divisible by {divider}.")
    else:
        print(f"{num} is not divisible by {divider}.")


# checkDivisibilityByNumber(100, 5)
# checkDivisibilityByNumber(101, 5)
# checkDivisibilityByNumber(25, 4)


# Q7. Ask the user for a character
# and check if it is a vowel (a, e, i, o, u) or a consonant.
vowel = {'a', 'i', 'u', 'e', 'o'}


def isVowel(alphabet):
    status = False
    for ch in vowel:
        if ch == alphabet:
            status = True
            break
        else:
            status = False

    return status


# print(isVowel('a'))
# print(isVowel('e'))
# print(isVowel('i'))
# print(isVowel('o'))
# print(isVowel('u'))
# print(isVowel('s'))

# Q8. Take a number from the user and check if it is divisible by both 3 and 7.
num = 21
if num % 3 == 0 and num % 7 == 0:
    print(f"{num} is divisible by 3 and 7.")
else:
    print(f"{num} is not divisible by 3 or 7 or both.")

# Q9. Ask the user for a year and check if it is a leap year.


# Q10. Take three numbers from the user and print the largest among them.
n1, n2, n3 = 32, 6, 51
max_num = (n1 if (n1 > n3) else n3) if (n1 > n2) else (n2 if (n2 > n3) else n3)
print(f"Maximum value among {n1}, {n2}, {n3} is {max_num}")

# Q11. Take a student's marks (0–100)
# and assign a grade (A: 90+, B: 80–89, C: 70–79, D: 60–69, F: below 60).


# Q12. Ask the user for a day number (1–7) and print the corresponding day of the week (e.g., 1 = Monday).


# Q13. Check whether a given single character is an uppercase letter, lowercase letter, digit, or special character.


# Q14. Build a simple calculator: take two numbers and an operator (+, -, *, /) from the user and print the result. Handle division by zero.


# Q15. Ask the user for the three sides of a triangle and check if it is valid (sum of any two sides must be greater than the third).


# Q16. If a triangle is valid, classify it as Equilateral (all sides equal), Isosceles (two sides equal), or Scalene (all sides different).


# Q17. Take a temperature in Celsius and print a weather message (< 0: Freezing, 0–15: Cold, 16–25: Pleasant, 26–35: Warm, > 35: Hot).


# Q18. Ask for a password string and check if it is "strong" (at least 8 characters long and contains at least one digit).


# Q19. Take a number and check if it is a 3-digit number (between 100 and 999, inclusive).


# Q20. Electricity bill calculator: calculate the bill based on units consumed (first 100 units: ₹5/unit, next 100 units: ₹7/unit, above 200 units: ₹10/unit).


# Q21. Take the cost price and selling price of an item and print whether it made a Profit, Loss, or No profit, no loss, along with the amount.


# Q22. Ask the user for (x, y) coordinates of a point and determine which quadrant it lies in (1st, 2nd, 3rd, 4th), on an axis, or at the origin.


# Q23. Check whether a given string is a palindrome (reads the same forwards and backwards, ignoring case).


# Q24. Ticket pricing system: ask for age and whether it is a weekend (yes/no). Children (< 12) pay ₹100, adults pay ₹200, seniors (>= 60) pay ₹120—with a ₹50 surcharge on weekends.


# Q25. Check whether the roots of a quadratic equation ($ax^2 + bx + c = 0$) are real and distinct, real and equal, or imaginary using the discriminant ($b^2 - 4ac$).
