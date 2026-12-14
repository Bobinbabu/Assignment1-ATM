
# 1. Declare Integer, Character, Float, Double and Boolean and Display
# ------------------------------------------------------------------------------>

# integer = 10
# character = 'A'
# float_number = 10.5
# double_number = 25.6789
# boolean = True

# print("Integer:", integer)
# print("Character:", character)
# print("Float:", float_number)
# print("Double:", double_number)
# print("Boolean:", boolean)

# # 2. Program to Print "Hello World"
# ------------------------------------------------------------------------------>

# print("Hello, World!")

# # 3. Program to Find the Sum of Two Numbers
# ------------------------------------------------------------------------------>

# a = 10
# b = 20

# sum = a + b

# print("Sum =", sum)

# # 4. Program to Find the Difference of Two Numbers
# ------------------------------------------------------------------------------>

# a = 20
# b = 10

# difference = a - b

# print("Difference =", difference)

# # 5. Program to Find the Cube of a Number
# ------------------------------------------------------------------------------>

# num = 5

# cube = num * num * num

# print("Cube =", cube)

# # 6. Program to Swap Two Numbers
# ------------------------------------------------------------------------------>

# a = 10
# b = 20

# print("Before Swapping:")
# print("a =", a)
# print("b =", b)

# a, b = b, a

# print("After Swapping:")
# print("a =", a)
# print("b =", b)

# # 7. Program to Find the Factorial of a Number
# ------------------------------------------------------------------------------>

# num = 5
# factorial = 1

# for i in range(1, num + 1):
#     factorial = factorial * i

# print("Factorial =", factorial)



#8. check whether a given year is a leap year 
# ------------------------------------------------

# year = int(input("Enter a year: "))

# if year % 4 == 0:
#     if year % 100 == 0:
#         if year % 400 == 0:
#             print(year, "is a leap year")
#         else:
#             print(year, "is not a leap year")
#     else:
#         print(year, "is a leap year")
# else:
#     print(year, "is not a leap year")


#9. check whether a character is a vowel or consonant
# ---------------------------------------------------------

# char = input("Enter a character: ")

# if char in 'aeiouAEIOU':
#     print(char, "is a vowel")
# else:
#     print(char, "is a consonant")

#10. check whether a person is eligible for driving license based on age
# ----------------------------------------------------------------------------

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible for a driving license")
# else:
#     print("You are not eligible for a driving license")


#11. find the greatest among three numbers
# ------------------------------------------------

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a >= b and a >= c:
#     print(a, "is the greatest")
# elif b >= a and b >= c:
#     print(b, "is the greatest")
# else:
#     print(c, "is the greatest")

# 12. find the smallest among three numbers
# ------------------------------------------------

# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a <= b and a <= c:
#     print(a, "is the smallest")
# elif b <= a and b <= c:
#     print(b, "is the smallest")
# else:
#     print(c, "is the smallest")

#13. check whether a number is positive, negative or zero
# -------------------------------------------------------------

# a = int(input("Enter a number: "))

# if a > 0:
#     print(a, "is a positive number")
# elif a < 0:
#     print(a, "is a negative number")
# else:
#     print(a, "is zero")

#14. calculate a student's grade based on marks
# -------------------------------------------------------------

# marks = float(input("Enter the student's marks: "))

# if marks >= 90 and marks <= 100:
#     print("Grade: A")
# elif marks >= 80 and marks < 89:
#     print("Grade: B")
# elif marks >= 70 and marks < 79:
#     print("Grade: C")
# elif marks >= 60 and marks < 69:
#     print("Grade: D")
# elif marks >= 40 and marks < 59:
#     print("Grade: E")
# else:
#     print("Grade: Fail")

#15. calculate the electricity bill based on the number of units consumed
# ----------------------------------------------------------------------------

# units = float(input("Enter the number of units consumed: "))

# if units <= 100:
#     bill = units * 1.50

# elif units <= 200:
#     bill = (100 * 1.50) + ((units - 100) * 2.50)

# elif units <= 300:
#     bill = (100 * 1.50) + (100 * 2.50) + ((units - 200) * 4.00)    

# else:
#     bill = (100 * 1.50) + (100 * 2.50) + (200 * 4.00) + ((units - 300) * 6.00)

# print("The electricity bill is: Rs.", bill)

#16. check whether a character is an uppercase or lowercase letter, digit or special character    
# -----------------------------------------------------------------------------------------------

# a = input("Enter a character: ")

# if a.isupper():
#     print(a, "is an uppercase letter")

# elif a.islower():
#     print(a, "is a lowercase letter")

# elif a.isdigit():
#     print(a, "is a digit")

# else:
#     print(a, "is a special character")


#17. check whether three sides can from a valid triangle 
#-------------------------------------------------------------

# a = float(input("Enter the length of the first side: "))
# b = float(input("Enter the length of the second side: "))
# c = float(input("Enter the length of the third side: "))

# if a + b > c and b + c > a and a + c > b:
#     print("The given sides can form a valid triangle")
# else:
#     print("The given sides cannot form a valid triangle")


#18. identify the type of triangle
# ------------------------------------


# a = float(input("Enter the length of the first side: "))
# b = float(input("Enter the length of the second side: "))
# c = float(input("Enter the length of the third side: "))

# if a + b > c and b + c > a and a + c > b:
#     if a == b == c:
#         print("The triangle is equilateral")
#     elif a == b or b == c or a == c:
#         print("The triangle is isosceles")
#     else:
#         print("The triangle is scalene")
# else:
#     print("The given sides do not form a valid triangle")


#19. calculate the bonus of an employee based on years of experience
# --------------------------------------------------------------------

# years_of_experience = int(input("Enter the number of years of experience: "))

# if years_of_experience >= 10:
#     bonus = 1000
# elif years_of_experience >= 5:
#     bonus = 500
# else:
#     bonus = 100

# print("The bonus amount is: Rs.", bonus)


#print numbers from 1 to 10 using a while loop
# --------------------------------------------------------------------->

# i = 1
# while i <= 10:
#     print(i)
#     i += 1

#print numbers from 10 to 1 reverse order
# --------------------------------------------------------------->

# i = 10
# while i >= 0:
#     print(i)
#     i -= 1

#print all even numbers from 1 to 50
# ----------------------------------------------------->

# i = 1
# while i <= 50:
#     if i % 2 == 0:
#         print(i)
#     i += 1

#print all odd numbers from 1 to 50
# ----------------------------------------------------->

# i = 1
# while i <= 50:
#     if i % 2 != 0:
#         print(i)
#     i += 1

#print numbers from 1 to 100.
# ---------------------------------------------------->

# i = 1
# while i <= 100:
#     print(i)
#     i += 1

#print multiples of 5 from 5 to 100.
# ---------------------------------------------------->

# i = 5
# while i <= 100:
#     a = 5
#     print(i, "x", a, "=", i * a)
#     i += 1

# print multiples of 10 from 10 to 100.
# ------------------------------------------------------>

# i = 10
# while i <= 100:
#     a = 10
#     print(i, "x", a, "=", i * a)
#     i += 1

#print numbers from 20 to 1.
# -------------------------------------------------->

# i = 20
# while  i >= 0:
#     print(i)
#     i -= 1

# print the first 10 natural numbers.
# ----------------------------------------------------->

# i = 1
# while i <= 10:
#     print(i, end=" ")
#     i += 1


# print the first 20 even numbers.
# -------------------------------------------------------->


# i = 1
# while i <= 40:
#     if i % 2 == 0:
#         print(i)
#     i += 1

#OR

# i = 2
# count = 1
# while count <= 20:
#     print(i)
#     i += 2
#     count += 1 


# 11. Write a program to find the sum of numbers from 1 to 10.
# -------------------------------------------------------------------------------------->

# i = 1
# sum = 0
# while i <= 10:
#     sum = sum + i
#     print(sum)
#     i += 1


# 12. Write a program to find the sum of numbers from 1 to N.
# -------------------------------------------------------------------------------------->

# n = int(input("Enter the number: "))
# i = 1
# sum = 0
# while i <= n:
#     sum = sum + i
#     print(sum)
#     i += 1


# 13. Write a program to find the sum of all even numbers from 1 to 100.
# -------------------------------------------------------------------------------------->

# i = 1
# sum = 0
# while i <= 100:
#     if i % 2 == 0:
#         sum = sum + i
#     i += 1
# print(sum)    

# OR

# i = 2
# sum = 0
# while i <= 100:
#     sum = sum + i
#     i += 2
# print(sum)

# 14. Write a program to find the sum of all odd numbers from 1 to 100.
# -------------------------------------------------------------------------------------->

# i = 1
# sum = 0
# while i <= 100:
#     if i % 2 != 0:
#         sum = sum + i
#     i += 1
# print(sum)   

#OR

# i = 1
# sum = 0
# while i <= 100:
#     sum = sum + i
#     i += 2
# print(sum)


# 15. Write a program to count how many numbers are between 1 and 100.
# -------------------------------------------------------------------------------------->

# i = 1
# count = 0
# while i <= 100:
#     count += 1
#     i += 1
# print(count)

#OR

# count = 0
# num = 1
# while num <= 100:
#     if num > 1 or num < 100:
#         count += 1
#     num += 1
# print(count)


# 16. Write a program to count the number of even numbers between 1 and 50.
# -------------------------------------------------------------------------------------->

# i = 1
# count = 0
# while i <= 50:
#     if i % 2 == 0:
#         count += 1
#     i += 1
# print(count)        


# 17. Write a program to count the number of odd numbers between 1 and 50.
# -------------------------------------------------------------------------------------->

# i = 1
# count = 0
# while i <= 50:
#     if i % 2 != 0:
#         count += 1
#     i += 1
# print(count) 


# 18. Write a program to calculate the average of numbers from 1 to N.
# -------------------------------------------------------------------------------------->

# n = int(input("Enter The Number: "))
# i = 1
# a = 0
# while i <= n:
#     a += 1
#     i += 12
# avarage = a / n
# print(avarage)


# 19. Write a program to find the sum of multiples of 5 between 1 and 100.
# -------------------------------------------------------------------------------------->

# i = 1
# sum = 0

# while i <= 100:
#     if i % 5 == 0:
#         sum = sum + i
#     i += 1
# print(sum)

# 20. Write a program to calculate the sum of squares of numbers from 1 to N.
# -------------------------------------------------------------------------------------->

# n = int(input("Enter the Number: "))
# i = 1
# sum = 0

# while i <= n:
#     sum += i * i
#     i += 1
# print(sum)

#OR

# n = int(input("Enter the Number: "))
# i = 1
# sum = 0

# while i <= n:
#     sum = sum +(i * i)
#     i += 1
# print(sum)

# 21.	Write a program to display the multiplication table of a given number.
# --------------------------------------------------------------------------------------------------->

# a = int(input("enter the Number: "))
# i = 1
# while i <= 10:
#     print(i, "x", a, "=", i * a)
#     i += 1


# 22.	Write a program to calculate the factorial of a given number.
# --------------------------------------------------------------------------------------------------->

# n = int(input("Enter a number: "))

# if n < 0:
#     print("Factorial is not defined for negative numbers")
# else:
#     fact = 1
#     i = 1
#     while i <= n:
#         fact *= i
#         i += 1
#     print("Factorial:", fact)

# 23.	Write a program to find the power of a number without using the ** operator.
# --------------------------------------------------------------------------------------------------->

# base = int(input("Enter base: "))
# exp = int(input("Enter exponent (0 or more): "))

# result = 1
# i = 1
# while i <= exp:
#     result *= base
#     i += 1
# print("Result:", result)

# 24.	Write a program to print the squares of numbers from 1 to 10.
# --------------------------------------------------------------------------------------------------->

# i = 1
# while i <= 10:
#     print(i, "squared =", i * i)
#     i += 1

# 25.	Write a program to print the cubes of numbers from 1 to 10.
# --------------------------------------------------------------------------------------------------->

# i = 1
# while i <= 10:
#     print(i, "cubed =", i * i * i)
#     i += 1

# 26.	Write a program to find the sum of the first N natural numbers.
# --------------------------------------------------------------------------------------------------->

# n = int(input("Enter N: "))

# total = 0
# i = 1
# while i <= n:
#     total += i
#     i += 1
# print("Sum:", total)

# 27.	Write a program to find the product of numbers from 1 to N.
# --------------------------------------------------------------------------------------------------->

# n = int(input("Enter N: "))

# product = 1
# i = 1
# while i <= n:
#     product *= i
#     i += 1
# print("Product:", product)

# 28.	Write a program to find the sum of digits of a given number.
# --------------------------------------------------------------------------------------------------->

# n = abs(int(input("Enter a number: ")))

# total = 0
# while n > 0:
#     total += n % 10
#     n //= 10
# print("Sum of digits:", total)

# 29.	Write a program to reverse a given number.
# --------------------------------------------------------------------------------------------------->

# num = int(input("Enter a number: "))
# n = abs(num)

# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n //= 10

# if num < 0:
#     rev = -rev
# print("Reversed number:", rev)

# 30.	Write a program to count the number of digits in a given number.
# --------------------------------------------------------------------------------------------------->

# n = abs(int(input("Enter a number: ")))

# count = 1
# while n >= 10:
#     n //= 10
#     count += 1
# print("Number of digits:", count)

# 31.	Write a program to check whether a given number is a palindrome.
# --------------------------------------------------------------------------------------------------->

# num = int(input("Enter a number: "))
# n = num

# rev = 0
# while n > 0:
#     rev = rev * 10 + n % 10
#     n //= 10

# if num == rev:
#     print("Palindrome")
# else:
#     print("Not a palindrome")

# 32.	Write a program to check whether a given number is an Armstrong number.
# --------------------------------------------------------------------------------------------------->

# num = int(input("Enter a positive number: "))
# digits = len(str(num))
# n = num

# total = 0
# while n > 0:
#     d = n % 10
#     total += d ** digits
#     n //= 10

# if total == num:
#     print("Armstrong number")
# else:
#     print("Not an Armstrong number")

# 33.	Write a program to check whether a given number is a prime number.
# --------------------------------------------------------------------------------------------------->

# num = int(input("Enter a number: "))

# is_prime = num > 1
# i = 2
# while i * i <= num:
#     if num % i == 0:
#         is_prime = False
#         break
#     i += 1

# if is_prime:
#     print("Prime number")
# else:
#     print("Not a prime number")

# 34.	Write a program to print all prime numbers between 1 and 100.
# --------------------------------------------------------------------------------------------------->

# num = 2
# while num <= 100:
#     is_prime = True
#     i = 2
#     while i * i <= num:
#         if num % i == 0:
#             is_prime = False
#             break
#         i += 1
#     if is_prime:
#         print(num, end=" ")
#     num += 1

# 35.	Write a program to check whether a given number is a perfect number.
# --------------------------------------------------------------------------------------------------->

# num = int(input("Enter a number: "))

# total = 0
# i = 1
# while i < num:
#     if num % i == 0:
#         total += i
#     i += 1

# if num > 0 and total == num:
#     print("Perfect number")
# else:
#     print("Not a perfect number")

# 36.	Write a program to find the largest digit in a given number.
# --------------------------------------------------------------------------------------------------->

# n = abs(int(input("Enter a number: ")))

# largest = n % 10
# n //= 10
# while n > 0:
#     d = n % 10
#     if d > largest:
#         largest = d
#     n //= 10
# print("Largest digit:", largest)

# 37.	Write a program to find the smallest digit in a given number.
# --------------------------------------------------------------------------------------------------->

# n = abs(int(input("Enter a number: ")))

# smallest = n % 10
# n //= 10
# while n > 0:
#     d = n % 10
#     if d < smallest:
#         smallest = d
#     n //= 10
# print("Smallest digit:", smallest)

# 38.	Write a program to count the number of even digits and odd digits in a given number.
# --------------------------------------------------------------------------------------------------->

# n = abs(int(input("Enter a number: ")))

# even = 0
# odd = 0
# while True:
#     if (n % 10) % 2 == 0:
#         even += 1
#     else:
#         odd += 1
#     n //= 10
#     if n == 0:
#         break

# print("Even digits:", even)
# print("Odd digits:", odd)

# 39.	Write a program to find the product of digits of a given number.
# --------------------------------------------------------------------------------------------------->

# n = abs(int(input("Enter a number: ")))

# product = 1
# while True:
#     product *= n % 10
#     n //= 10
#     if n == 0:
#         break
# print("Product of digits:", product)

# 40.	Write a program to check whether a given number is a strong number.
# --------------------------------------------------------------------------------------------------->

# num = int(input("Enter a number: "))
# n = num

# total = 0
# while n > 0:
#     d = n % 10
#     fact = 1
#     i = 1
#     while i <= d:
#         fact *= i
#         i += 1
#     total += fact
#     n //= 10

# if num > 0 and total == num:
#     print("Strong number")
# else:
#     print("Not a strong number")

# 41.	Write a program to create a simple ATM menu using a while loop. 
#       The user should be able to check balance, deposit money, withdraw money, and exit.
# --------------------------------------------------------------------------------------------------->

# balance = 1000

# while True:
#     print("\n1. Check Balance\n2. Deposit\n3. Withdraw\n4. Exit")
#     choice = input("Enter your choice: ")

#     if choice == "1":
#         print("Balance:", balance)
#     elif choice == "2":
#         amount = float(input("Amount to deposit: "))
#         if amount > 0:
#             balance += amount
#             print("Deposited successfully")
#         else:
#             print("Invalid amount")
#     elif choice == "3":
#         amount = float(input("Amount to withdraw: "))
#         if amount <= 0:
#             print("Invalid amount")
#         elif amount > balance:
#             print("Insufficient balance")
#         else:
#             balance -= amount
#             print("Please collect your cash")
#     elif choice == "4":
#         print("Thank you")
#         break
#     else:
#         print("Invalid choice")

# 42.	Write a program to create a simple login system. 
#       Allow the user to enter a password until the correct password is entered.
# --------------------------------------------------------------------------------------------------->

# correct_password = "python123"

# password = input("Enter password: ")
# while password != correct_password:
#     print("Wrong password, try again")
#     password = input("Enter password: ")
# print("Login successful")

# 43.	Write a program to ask the user to enter numbers. 
#       continuously and calculate their sum. Stop when the user enters 0.
# --------------------------------------------------------------------------------------------------->

# total = 0
# while True:
#     num = int(input("Enter a number (0 to stop): "))
#     if num == 0:
#         break
#     total += num
# print("Sum:", total)

# 44.	Write a program to create a number guessing game. 
#       The user should continue guessing until they find the correct number.
# --------------------------------------------------------------------------------------------------->

# import random

# secret = random.randint(1, 100)
# guess = 0
# attempts = 0

# while guess != secret:
#     guess = int(input("Guess a number (1-100): "))
#     attempts += 1
#     if guess < secret:
#         print("Too low")
#     elif guess > secret:
#         print("Too high")

# print("Correct! Attempts:", attempts)

# 45.	Write a program to display a menu-driven calculator that performs 
#       addition, subtraction, multiplication, and division until the user chooses to exit.
# --------------------------------------------------------------------------------------------------->

# while True:
#     print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
#     choice = input("Enter your choice: ")

#     if choice == "5":
#         print("Goodbye")
#         break
#     if choice not in ("1", "2", "3", "4"):
#         print("Invalid choice")
#         continue

#     a = float(input("First number: "))
#     b = float(input("Second number: "))

#     if choice == "1":
#         print("Result:", a + b)
#     elif choice == "2":
#         print("Result:", a - b)
#     elif choice == "3":
#         print("Result:", a * b)
#     elif b == 0:
#         print("Cannot divide by zero")
#     else:
#         print("Result:", a / b)

# 46.	Write a program to accept marks of students continuously and calculate the total marks. 
#       Stop when the user enters -1.
# --------------------------------------------------------------------------------------------------->

# total = 0
# while True:
#     marks = float(input("Enter marks (-1 to stop): "))
#     if marks == -1:
#         break
#     if marks < 0:
#         print("Invalid marks")
#         continue
#     total += marks
# print("Total marks:", total)

# 47.	Write a program to accept numbers from the user until a negative number is 
#       entered and count how many positive numbers were entered.
# --------------------------------------------------------------------------------------------------->

# count = 0
# while True:
#     num = int(input("Enter a number (negative to stop): "))
#     if num < 0:
#         break
#     if num > 0:
#         count += 1
# print("Positive numbers entered:", count)

# 48.	Write a program to simulate a ticket booking system 
#       where the user can book tickets until the available tickets become zero.
# --------------------------------------------------------------------------------------------------->

# tickets = 50

# while tickets > 0:
#     print("\nAvailable tickets:", tickets)
#     book = int(input("How many tickets to book? "))

#     if book <= 0:
#         print("Enter a valid number")
#     elif book > tickets:
#         print("Not enough tickets")
#     else:
#         tickets -= book
#         print("Booked", book, "tickets")

# print("All tickets are sold out")

# 49.	Write a program to accept a number and repeatedly divide it by 2 until 
#       it becomes less than or equal to 1. Display each result.
# --------------------------------------------------------------------------------------------------->

# num = float(input("Enter a number: "))

# while num > 1:
#     num /= 2
#     print(num)

# 50.	Write a program to generate the Fibonacci series up to N terms using a while loop.
# --------------------------------------------------------------------------------------------------->

# n = int(input("Enter number of terms: "))

# a, b = 0, 1
# i = 0
# while i < n:
#     print(a, end=" ")
#     a, b = b, a + b
#     i += 1


