# 40 Python programs using while and continue

# ===== Level 1 - Basic Programs =====

# Q1  # 1 to 10, skip 5
# ------------------------------------------------->
i = 0
while i < 10:
    i += 1
    if i == 5:
        continue
    print(i)

# Q2 # 1 to 20, skip 10
# ------------------------------------------------->

i = 0
while i < 20:
    i += 1
    if i == 10:
        continue
    print(i)

# 3 # 1 to 50, skip even
# ------------------------------------------------->

i = 0
while i < 50:
    i += 1
    if i % 2 == 0:
        continue
    print(i)
# Q4 # 1 to 50, skip odd
# ------------------------------------------------->

i = 0
while i < 50:
    i += 1
    if i % 2 != 0:
        continue
    print(i)

# Q5 # 1 to 30, skip multiples of 5
# ------------------------------------------------->

i = 0
while i < 30:
    i += 1
    if i % 5 == 0:
        continue
    print(i)

# Q6 # 10 to 1, skip 5
i = 11
while i > 1:
    i -= 1
    if i == 5:
        continue
    print(i)

# Q7 # 1 to 100, skip divisible by 10
# ------------------------------------------------->

i = 0
while i < 100:
    i += 1
    if i % 10 == 0:
        continue
    print(i)

# Q8 # 1 to 20, skip divisible by both 2 and 3
# ------------------------------------------------->

i = 0
while i < 20:
    i += 1
    if i % 2 == 0 and i % 3 == 0:
        continue
    print(i)

# ===== Level 2 - User Input Programs =====

# print("\n--- Q9  # print positives, stop at 0
# ------------------------------------------------->

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    if num < 0:
        continue
    print("Positive:", num)

# Q10 # 10 numbers, print only odd
# ------------------------------------------------->

i = 0
while i < 10:
    i += 1
    num = int(input("Enter a number: "))
    if num % 2 == 0:
        continue
    print("Odd:", num)

# Q11 # 10 numbers, print only even
# ------------------------------------------------->

i = 0
while i < 10:
    i += 1
    num = int(input("Enter a number: "))
    if num % 2 != 0:
        continue
    print("Even:", num)

# Q12  # sum of positives, stop at 0
# ------------------------------------------------->

total = 0
while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    if num < 0:
        continue
    total += num
print("Sum =", total)

# Q13  # skip numbers greater than 100
# ------------------------------------------------->

i = 0
while i < 10:
    i += 1
    num = int(input("Enter a number: "))
    if num > 100:
        continue
    print(num)

# Q14  # count positives, skip zero and negatives
# ------------------------------------------------->

count = 0
while True:
    text = input("Enter a number (press Enter to stop): ").strip()
    if text == "":
        break
    if int(text) <= 0:
        continue
    count += 1
print("Positive count =", count)

# Q15 # sum, skipping divisible by 5
# ------------------------------------------------->

i = 0
total = 0
while i < 10:
    i += 1
    num = int(input("Enter a number: "))
    if num % 5 == 0:
        continue
    total += num
print("Sum =", total)

# ===== Level 3 - Mathematical Programs =====

# Q16 # 1 to 100, skip divisible by 3
# ------------------------------------------------->

i = 0
while i < 100:
    i += 1
    if i % 3 == 0:
        continue
    print(i)

# Q17  # sum 1 to 100, excluding multiples of 5
# ------------------------------------------------->

i = 0
total = 0
while i < 100:
    i += 1
    if i % 5 == 0:
        continue
    total += i
print("Sum =", total)

# Q18  # sum of odd numbers
# ------------------------------------------------->

i = 0
total = 0
while i < 100:
    i += 1
    if i % 2 == 0:
        continue
    total += i
print("Sum =", total)

# Q19 # sum of even numbers
# ------------------------------------------------->

i = 0
total = 0
while i < 100:
    i += 1
    if i % 2 != 0:
        continue
    total += i
print("Sum =", total)

# Q20  # multiplication table, skip 5th
# ------------------------------------------------->

n = int(input("Enter a number: "))
i = 0
while i < 10:
    i += 1
    if i == 5:
        continue
    print(n, "x", i, "=", n * i)

# Q21 # squares, skip those divisible by 4
# ------------------------------------------------->

i = 0
while i < 20:
    i += 1
    if (i * i) % 4 == 0:
        continue
    print(i * i)

# Q22 # product 1 to 10, skip multiples of 3
# ------------------------------------------------->

i = 0
product = 1
while i < 10:
    i += 1
    if i % 3 == 0:
        continue
    product *= i
print("Product =", product)

# Q23 # average 1 to 50, excluding divisible by 5
# ------------------------------------------------->

i = 0
total = 0
count = 0
while i < 50:
    i += 1
    if i % 5 == 0:
        continue
    total += i
    count += 1
print("Average =", total / count)

# ===== Level 4 - Number Logic Programs =====

# Q24 # 1 to 100, excluding primes
# ------------------------------------------------->

num = 0
while num < 100:
    num += 1
    factors = 0
    d = 1
    while d <= num:
        if num % d == 0:
            factors += 1
        d += 1
    if factors == 2:  # prime
        continue
    print(num)

# Q25 # primes from 1 to 100
# ------------------------------------------------->

num = 0
while num < 100:
    num += 1
    factors = 0
    d = 1
    while d <= num:
        if num % d == 0:
            factors += 1
        d += 1
    if factors != 2:  # not prime
        continue
    print(num)

# Q26 # divisible by both 3 and 5
# ------------------------------------------------->

i = 0
while i < 100:
    i += 1
    if i % 3 != 0 or i % 5 != 0:
        continue
    print(i)

# Q27 # print digits, skip zeros
# ------------------------------------------------->

digits = str(abs(int(input("Enter a number: "))))
i = 0
while i < len(digits):
    d = digits[i]
    i += 1
    if d == "0":
        continue
    print(d)

# Q28 # count non-zero digits
# ------------------------------------------------->

n = abs(int(input("Enter a number: ")))
count = 0
while n > 0:
    d = n % 10
    n //= 10
    if d == 0:
        continue
    count += 1
print("Non-zero digits =", count)

# Q29 # sum of digits, excluding even digits
# ------------------------------------------------->

n = abs(int(input("Enter a number: ")))
total = 0
while n > 0:
    d = n % 10
    n //= 10
    if d % 2 == 0:
        continue
    total += d
print("Sum of odd digits =", total)

# Q30 # product of odd digits
# ------------------------------------------------->

n = abs(int(input("Enter a number: ")))
product = 1
found = False
while n > 0:
    d = n % 10
    n //= 10
    if d % 2 == 0:
        continue
    product *= d
    found = True
if found:
    print("Product of odd digits =", product)
else:
    print("No odd digits")

# Q31 # skip numbers ending in 5
# ------------------------------------------------->

i = 0
while i < 100:
    i += 1
    if i % 10 == 5:
        continue
    print(i)

# Q32 # not divisible by 2, 3 or 5
# ------------------------------------------------->

i = 0
while i < 100:
    i += 1
    if i % 2 == 0 or i % 3 == 0 or i % 5 == 0:
        continue
    print(i)

# ===== Level 5 - Real-World Programs =====

# Q33: Student Marks
# ------------------------------------------------->

i = 0
total = 0
while i < 10:
    i += 1
    marks = float(input(f"Marks of student {i}: "))
    if marks < 0 or marks > 100:
        continue
    total += marks
print("Total valid marks =", total)

# Q34: Shopping System
# ------------------------------------------------->

i = 0
total = 0
while i < 10:
    i += 1
    price = float(input(f"Price of product {i}: "))
    if price == 0:
        continue
    total += price
print("Total price =", total)

# Q35: Attendance System
# ------------------------------------------------->

i = 0
present = 0
while i < 10:
    i += 1
    status = input(f"Student {i} (P/A): ").strip().upper()
    if status != "P":
        continue
    present += 1
print("Students present =", present)

# Q36: Login System
# ------------------------------------------------->

while True:
    password = input("Enter password: ")
    if password != "python123":
        print("Incorrect, try again")
        continue
    print("Login successful")
    break

# Q37: Bank Transaction
# ------------------------------------------------->

i = 0
total = 0
while i < 10:
    i += 1
    amount = float(input(f"Transaction {i}: "))
    if amount < 0:
        continue
    total += amount
print("Total of valid transactions =", total)

# Q38: Employee Salary
# ------------------------------------------------->

i = 0
total = 0
while i < 10:
    i += 1
    salary = float(input(f"Salary of employee {i}: "))
    if salary < 10000:
        continue
    total += salary
print("Total salary =", total)

# Q39: Number Filtering
# ------------------------------------------------->

while True:
    num = int(input("Enter a number (0 to stop): "))
    if num == 0:
        break
    if num % 7 == 0:
        continue
    print(num)

# Q40: Online Quiz
# ------------------------------------------------->

i = 0
answered = 0
while i < 10:
    i += 1
    answer = input(f"Answer {i} (press Enter to skip): ").strip()
    if answer == "":
        continue
    answered += 1
print("Answered questions =", answered)