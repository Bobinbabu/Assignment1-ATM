# Python while loop + break : 30 programs

# ========== Level 1 - Basic Programs ==========

# Program 1: 1 to 10, stop at 6
i = 1
while i <= 10:
    print(i)
    if i == 6:
        break
    i += 1

# Program 2: 1 onwards, stop at 15
i = 1
while True:
    print(i)
    if i == 15:
        break
    i += 1

#Program 3: 10 to 1, stop at 5
i = 10
while i >= 1:
    print(i)
    if i == 5:
        break
    i -= 1

#Program 4: Even numbers up to 20
i = 2
while True:
    print(i)
    if i == 20:
        break
    i += 2

# Program 5: Odd numbers up to 15
i = 1
while True:
    print(i)
    if i == 15:
        break
    i += 2

# Program 6: Multiples of 5 up to 50
i = 5
while True:
    print(i)
    if i == 50:
        break
    i += 5

# Program 7: 1 to 100, stop when greater than 25
i = 1
while i <= 100:
    if i > 25:
        break
    print(i)
    i += 1

# Program 8: Stop at a number divisible by 7
i = 1
while True:
    print(i)
    if i % 7 == 0:
        break
    i += 1


# ========== Level 2 - User Input Programs ==========

# Program 9: Stop on 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    print("You entered:", num)

# Program 10: Sum until a negative number
total = 0
while True:
    num = int(input("Enter a number (negative to stop): "))
    if num < 0:
        break
    total += num
print("Sum =", total)

# Program 11: Stop on 100
while True:
    num = int(input("Enter a number (100 to stop): "))
    if num == 100:
        break
    print("You entered:", num)

# Program 12: Stop on a number divisible by 10
while True:
    num = int(input("Enter a number: "))
    if num % 10 == 0:
        print(num, "is divisible by 10. Stopped.")
        break

# Program 13: Count numbers until 0
count = 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    count += 1
print("Total numbers entered =", count)

# Program 14: Sum of even numbers until an odd number
total = 0
while True:
    num = int(input("Enter a number (odd to stop): "))
    if num % 2 != 0:
        break
    total += num
print("Sum of even numbers =", total)

# Program 15: Stop on a number greater than 50
while True:
    num = int(input("Enter a number: "))
    if num > 50:
        print("Number is greater than 50. Stopped.")
        break


# ========== Level 3 - Math and Number Logic ==========

# Program 16: Multiplication table up to 5 
num = int(input("Enter a number: "))
i = 1
while True:
    print(num, "x", i, "=", num * i)
    if i == 5:
        break
    i += 1

# Program 17: Sum of natural numbers until above 100
total = 0
i = 1
while True:
    total += i
    if total > 100:
        break
    i += 1
print("Sum =", total, "| Last number added =", i)

# Program 18: Factorial, counter stops at 5
num = int(input("Enter a number: "))
fact = 1
i = 1
while i <= num:
    fact *= i
    if i == 5:
        break
    i += 1
print("Factorial of", min(num, 5), "=", fact)

# Program 19: Squares up to 100
i = 1
while True:
    square = i * i
    if square > 100:
        break
    print(square)
    i += 1

# Program 20: Cubes up to 500
i = 1
while True:
    cube = i ** 3
    if cube > 500:
        break
    print(cube)
    i += 1

# Program 21: First number divisible by 5 and 7
i = 1
while i <= 100:
    if i % 5 == 0 and i % 7 == 0:
        print("Found:", i)
        break
    i += 1

# Program 22: First even number divisible by 9
i = 1
while i <= 100:
    if i % 2 == 0 and i % 9 == 0:
        print("Found:", i)
        break
    i += 1

# Program 23: First number whose square is above 500
i = 1
while i <= 100:
    if i * i > 500:
        print("Found:", i, "| Square =", i * i)
        break
    i += 1


# ========== Level 4 - Real-World Programs ==========

# Program 24: Login System.

correct_password = "python123"
while True:
    password = input("Enter password: ")
    if password == correct_password:
        print("Login successful!")
        break
    print("Wrong password, try again.")

# Program 25: ATM Menu

balance = 1000.0
while True:
    print("\n1. Check Balance\n2. Deposit Money\n3. Withdraw Money\n4. Exit")
    choice = input("Enter choice: ")
    if choice == "1":
        print("Balance:", balance)
    elif choice == "2":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposited. Balance:", balance)
        else:
            print("Invalid amount")
    elif choice == "3":
        amount = float(input("Withdraw amount: "))
        if amount <= 0:
            print("Invalid amount")
        elif amount > balance:
            print("Insufficient balance")
        else:
            balance -= amount
            print("Withdrawn. Balance:", balance)
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice")

# Program 26: Number Guessing Game
secret = 7
while True:
    guess = int(input("Guess the number: "))
    if guess == secret:
        print("Correct!")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")

# Program 27: Shopping System
total = 0.0
while True:
    price = float(input("Enter product price (0 to stop): "))
    if price == 0:
        break
    if price < 0:
        print("Price cannot be negative")
        continue
    total += price
print("Total amount =", total)

# Program 28: Student Marks
total = 0
students = 0
while True:
    marks = int(input("Enter marks (-1 to stop): "))
    if marks == -1:
        break
    if marks < 0:
        print("Invalid marks")
        continue
    total += marks
    students += 1
print("Total marks =", total)
print("Number of students =", students)

# Program 29: Ticket Booking
tickets = 10
while True:
    print("Available tickets:", tickets)
    book = int(input("How many tickets? "))
    if book <= 0 or book > tickets:
        print("Invalid number of tickets")
        continue
    tickets -= book
    print(book, "ticket(s) booked")
    if tickets == 0:
        print("All tickets sold!")
        break

# Program 30: Menu-Driven Calculator
while True:
    print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit")
    choice = input("Enter choice: ")
    if choice == "5":
        print("Calculator closed")
        break
    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice")
        continue
    a = float(input("First number: "))
    b = float(input("Second number: "))
    if choice == "1":
        print("Result =", a + b)
    elif choice == "2":
        print("Result =", a - b)
    elif choice == "3":
        print("Result =", a * b)
    elif b == 0:
        print("Cannot divide by zero")
    else:
        print("Result =", a / b)