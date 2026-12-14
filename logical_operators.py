#Logical Operators

#AND
# --------------------------------------------------------------------------------->
# a = 10
# b = 20
# print(a > 0 and b == 20)  # True, both conditions are true
# print(a < 0 and b == 20)  # False, first condition is false
# print(a < 0 and b > 25)  # False, second condition is false

#OR
# --------------------------------------------------------------------------------->
# a = 10
# b = 20
# print(a > 0 or b == 20)  # True, first condition is true
# print(a < 0 or b == 20)  # True, second condition is true
# print(a < 0 or b > 25)  # False, both conditions are false

#NOT
# --------------------------------------------------------------------------------->
# a = 10
# b = 20
# print(not(a > 0 and b == 20))  # False, a > 0 is true, so not(a > 0 and b == 20) is false
# print(not(a < 0 and b == 20))  # True, a < 0 is false and b == 20 is true, so not(a < 0 and b == 20) is true
# print(not(a < 0 and b > 25))  # True, a < 0 is false, so not(a < 0 and b > 25) is true

# Membership opreators

#IN
# ---------------------------------------------------------------------------------->
# a = "python is a programming language"
# print("python" in a)  # True, "python" is present in the string
# print("java" in a)  # False, "java" is not present in the string

#NOT IN
# ---------------------------------------------------------------------------------->
# a = "python is a programming language"
# print("python" not in a)  # False, "python" is present in the string
# print("java" not in a)  # True, "java" is not present in the string

#Identity Operators
# == is check wheather two variables are equal each check wheather two variables refer to the same object in memory.

#IS
# ---------------------------------------------------------------------------------->
# a = 10
# b = 10
# print(a is b)  # True, both a and b refer to the same object in memory
# print (id(a))  # prints the memory address of a
# print (id(b))  # prints the memory address of b


#LIST
#----------------------------------------------------------------------------------------->
# list1 = [1, 2, 3]
# list2 = [1, 2, 3]
# print(list1 is list2)  # False, list1 and list2 refer to different objects in memory
# print (id(list1))  # prints the memory address of list1
# print (id(list2))  # prints the memory address of list2

# list1 = [1, 2, 3]
# list3 = list1
# print(list1 is list3)  # True, list1 and list3 refer to the same object in memory
# print (id(list1))  # prints the memory address of list1
# print (id(list3))  # prints the memory address of list3

#is not
# ---------------------------------------------------------------------------------->
# a = [1, 2, 3]
# b = [1, 2, 3]
# print (a is not b)  # True, a and b refer to different objects in memory

#Bitwise Operators


#disicion making
#IF ELSE
# ---------------------------------------------------------------------------------->

# a = int(input("Enter The Number :"))
# if a > 10:
#     print(a, "is a positive")
# else:
#     print(a, "is a negative")    

# Even or Odd Number
# ---------------------------------------------------------------------------------->

# a = int(input("Enter The Number :"))
# if a % 2 == 0:
#     print(a, "is a Even Number")
# else:
#     print(a, "is a Odd Number")

#divisible by 5
#----------------------------------------------------------------------------------->

# a = int(input("Enter The Number :"))
# if a % 5 == 0:
#     print(a, "is divisible by 5")
# else:
#     print(a, "is not divisible by 5")

#divisible by both 5 and 3
#----------------------------------------------------------------------------------->

# a = int(input("Enter The Number :"))
# if a % 5 == 0 and a % 3 == 0:
#     print(a, "is divisible by both 5 and 3")
# else:
#     print(a, "is not divisible by both 5 and 3")    

#Greatest two Number
# ----------------------------------------------------------------------------------->

# a = int(input("Enter The First Number :"))
# b = int(input("Enter The Second Number :"))
# if a > b:
#     print(a, "is the greatest")
# else:
#     print(b, "is the greatest")

#smallest two number
#------------------------------------------------------------------------------------>

# a = int(input("Enter The First Number :"))
# b = int(input("Enter The Second Number :"))
# if a < b:
#     print(a, "is the smallest")
# else:
#     print(b, "is the smallest")

#write a program to  check whether a given year is a leap year?



#IF ELIF-ELSE
#------------------------------------------------------------------------------------>

# a = int(input("Enter The Number :"))
# if a > 0:
#     print(a, "is a positive")
# elif a == 0:
#     print(a, "is zero")
# else:
#     print(a, "is a negative")


#nested if else
#------------------------------------------------------------------------------------>

# a = int(input("Enter The Number :"))#30
# if a > 0:#30 > 0
#     if a == 20:#30 == 20
#         print(a, "is positive and equal to 20")
#     else:
#         print(a, "is positive and not equal to 20") 
# else:
#     print(a, "is negative")

# Write a Python program to check whether a given number is divisible by both 2 and 5, 
# divisible only by 2, divisible only by 5, or not divisible by either 2 or 5 using nested if-else statements.
#---------------------------------------------------------------------------------------------------------------------->

# a = int(input("Enter the Number: "))

# if a % 2 == 0:
#     if a % 5 == 0:
#         print(a, "is divisible by both 2 and 5")
#     else:
#         print(a, "is divisible by 2 but not by 5")
# else:
#     if a % 5 == 0:
#         print(a, "is divisible by 5 but not by 2")
#     else:
#         print(a, "is not divisible by 2 or 5")

#---------------------------------------------------------------------------->


#Ternery operator(conditional experssion)
#---------------------------------------------------------------------------->

#Shorthand if

# num = int(input("Enter the Number: "))
# result = "even"if num % 2 == 0 else "odd"
# print(result)

#Shorthand if-else

# num = int(input("Enter the Number: "))
# result = "positive" if num > 0 else "negative" if num < 0 else "zero"
# print(result)

#LOOP (while, for)
#---------------------------------------------------------------------------->

#while loop

#i = 1
# while i <= 5:
#     print("hello")
#     i += 1

# i = 1
# while i <= 5:
#     print(i)
#     i += 1 #i=i+1

# i = 1
# sum = 0
# while i <= 5:
#     sum = sum + i
#     i += 1
# print(sum)

#reassignment 
#i = 100
#i = 200
# print(i) #200

#multiplication table 
#-------------------------------->

# i = 1
# while i <= 10:
#     print(i, "x", 5, "=", i * 5)
#     i += 1  

# num = int(input("Enter the number: "))
# i = 1
# while i <= 10:
#     print(i, "x", num, "=", i * num)
#     i += 1

# num = int(input("Enter the number: "))
# b = int(input("Enter the number of multiples: "))
# i = 1
# while i <= b:
#     print(i, "x", num, "=", i * num)
#     i += 1

#else statement in while loop
#------------------------------------>

# i = 1
# while i <= 5:
#     print(i)
#     i += 1
# else:
#     print("Finished")

#break, continue (jumps statement)
#---------------------------------------->

#break
#------------>

# i = 1
# while i <= 5:
#     if i == 3:
#         break
#     print(i)
#     i += 1
# print(i)


#while True or 1 it means always true infinite Loop
#----------------------------------------------------------->

# while True:
#     print("Hello")

# #OR

# while 1:
#     print("Hello")


#1 Print numbers from 1 to 20, but stop when a number divisible by 7 is found.
#-------------------------------------------------------------------------------------->

# i = 1
# while i <= 20:
#     if i % 7 == 0:
#         break
#     print(i)
#     i += 1


#2. print the first 10 multiples of a given number but stop if the result exceeds 50
#----------------------------------------------------------------------------------------->

# a = int(input("Enetr the Number: "))

# i = 1
# while i <= 10:
#     result = a * i
#     if result > 50:
#         break
#     print(a, "x", i, "=", result) 
#     i += 1

#3. ⁠Accept numbers continuously and stop when the user enters 0.
#---------------------------------------------------------------------------->


# while True:
    # a = int(input("Enter the Number: "))
    # if a == 0:
    #     break
    # print("you enterd", a)


#4. ⁠Accept numbers and count how many numbers are entered. Stop when the user enters 0.
# ---------------------------------------------------------------------------------------------->

# i = 1
# while True:
#     a = int(input("Enter the Number: "))
#     if a == 0:
#         break
#     print(i)
#     i += 1


# 5. ⁠Accept numbers and stop when a negative number is entered.
# --------------------------------------------------------------------->

# while True:
#     a = int(input("Enter The Number: "))
#     if a < 0:
#         break
#     print(a)

#------------------------------------------------------------------------------------------->

# continue
# ----------------->

# i = 0 
# while i < 5: #0<5 1<5 2<5 3<5 4<5 5<5
#     i += 1 #1 2 3 4 5 
#     if i == 3: #1==3 2==3 3==3 4==3 5==3
#         continue
#     print(i) #1 2 4 5 


# 1. Print numbers from 1 to 20, but skip all even numbers.
#------------------------------------------------------------------------->

# i = 0
# while i < 20:
#     i += 1
#     if i % 2 == 0:
#         continue
#     print(i)


# 2. ⁠Print numbers from 1 to 20, but skip all odd numbers.
# ------------------------------------------------------------------------->

# i = 0
# while i < 20:
#     i += 1
#     if i % 2 != 0:
#         continue
#     print(i)

# 3. ⁠Print numbers from 1 to 30, but skip numbers divisible by 3.
# ------------------------------------------------------------------------->

# i = 0
# while i < 30:
#     i += 1
#     if i % 3 == 0:
#         continue
#     print(i)

# 4. ⁠Print numbers from 1 to 50, but skip numbers divisible by both 3 and 5.
# -------------------------------------------------------------------------------------->

# i = 0
# while i < 50:
#     i += 1
#     if i % 3 == 0 or i % 5 == 0: 
#         continue
#     print(i)

# 5. ⁠Print the multiplication table of a number, but skip the 5th multiplication.
# --------------------------------------------------------------------------------------->

# a = int(input("Enter the Number: "))

# i = 0
# while i < 10:
#     i += 1
#     if i == 5:
#         continue
#     print(i, "x", a, "=", i * a)


#for Loop
#--------------------------------------------------------->

# for variable in sequence
    # setattrements

# a = [10, 20, 30, 40, 50]
# for i in a:
    # print("hello world")
    # print(i)

# a = [1, 2, 3, 4, 5]
# sum = 0
# for i in a:
#     sum += i
# print(sum)

# multilication table for Loop
# ------------------------------------------------------>

# a = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# b = int(input("Enter the Number: "))

# for i in a:
#     print(b, "x", i, "=", b * i)

#Range 
# -------------------------------------------->

# print(list(range(20)))
# print(list(range(1, 11)))
# print(list(range(10, 51)))
# print(list(range(1, 13, 2)))

# for i in range(1, 11):
#     print(i)

# multiplication table range
# --------------------------------------->

# a = int(input("Enter the number: "))
# for i in range(1, 11):
#     print(a, "x", i, "=", a * i)

# reverse multiplication table
# ------------------------------------------>

# a = int(input("Enter the number: "))
# for i in range(10, 0, -1):
#     print(a, "x", i, "=", a * i)

# for else
# --------------------------------------------->

# for i in range(1, 11):
#     print(i)
# else:
#     print("Finished")


# break
# --------------------------------------------->

# for i in range(1, 11):
#     if i == 5:
#         break
#     print(i)


# continue
# --------------------------------------------->

# for i in range(1, 11):
#     if i == 5:
#         continue
#     print(i)


#pass it means In Python, pass is a keyword that does nothing. 
#It is used as a placeholder when you want to write a block of code but haven't decided what to put inside it yet.
# ---------------------------------------->

# for i in range(1, 11):
#     pass
# print("hello world")


#nested loop
# --------------------------->

# for  var1 in iterable:
#     for var2 in iterable:
#         block of code


# colors = ["Red", "Green", "Blue"]
# fruits = ["Apple", "Banana", "Mango"]
# for i in colors:
#     for j in fruits:
#         print(i, "-", j)


# Data Types
# -------------------------------------------------------------------->

#primitive datatype - integer, float, complex, boolean, string - are the basic datatypes used to store single value
#Non primitive datatype - list, tuple, sse, dictionary - are the data types used to store multiple values

#numeric datatypes
#integer - int - positive, negative pr zero - whole number without  a decimal point

# a = 10 or -10 or 2452896553
# print(a)
# print(type(a))

#float - decimal point number
# ----------------------------------->
# a = 4.56 or -4.56 or 5.254125874
# print(a)
# print(type(a))

# print(type(a)) prints the data type of the variable a.

# Two parts:

# type(a) returns the type (class) of the object stored in a.
# print(...) displays that result on the screen.

#complex - complex number is a number that can be expressed in the form of a + ib where a and b real numbers i is the imaginary unit

# a = 3 + 4j
# print(a)
# print(type(a))

# type casting - it is the process of converting one datatype to another datatype
# impilicit type casting - automatic conversion of one datatype to another datatype by python
# a = 10 #int 10.0
# b = 20.5 #float
# c = a + b # float convert
# print(c)
# print(type(c))

#explicit type casting - manual conversion of one datatype to another by programmer

# integer to float
# a = 10
# print(a)
# print(type(a))
# b = float(a)
# print(b)
# print(type(b))

# int() - float to integer
# a = 10.0
# print(a)
# print(type(a))
# b = int(a)
# print(b)
# print(type(b))

# complex() - int, float to complex

# int to complex
# a = complex(5)
# print(a)          # (5+0j)

# float to complex
# b = complex(3.14)
# print(b)          # (3.14+0j)

# two numbers: real and imaginary parts
# c = complex(2, 3)
# print(c)          # (2+3j)

# mixing int and float
# d = complex(4, 2.5)
# print(d)          # (4+2.5j)

# string to complex (no spaces around the + or -)
# e = complex("3+4j")
# print(e)          # (3+4j)

# accessing parts
# print(c.real)     # 2.0
# print(c.imag)     # 3.0
# print(type(c))    # <class 'complex'>

# complex() - int, float - you cannot convert to int or float

# sequence datatype
# Sequence types in Python: str, list, tuple, range (plus bytes, bytearray)

# string - sequence of characters enclosed in single or duble quotes
# ------------------------------------------------------------------------>
# a = "hello"
# print(a)
# print(type(a))

# #multiline string stored in triple quotes
# ---------------------------------------------------------->
# a = """This is line one
# This is line two
# This is line three"""
# print(a)
# print(type(a))

#indexing - accessing individual characters of a string using index

# a = ["apple", "banana", "cherry", "date"]

# a[0]    # 'apple'   (first item)
# a[1]    # 'banana'
# a[3]    # 'date'    (last item)
# index:     0       1        2        3
#          apple  banana   cherry    date
# index:    -4      -3       -2       -1

# a = "hello world"
# print(a)
#left to right indexing - start from 0
# print(a[0])
# print(a[5])
# print(a[6])
#right to left indexing - start from -1
# print(a[-1])
# print(a[-5])
# print(a[-6])

#slicing - accessing a range of characters from a string using index ":"
#positive slicing
a = "hello python programming"
# print(a[[strat:end-1]])
# print(a[0:7])
# print(a[1:4])
# print(a[1:])#starts with 1 and rest of the string
# print(a[:4])#strat with 0
# print(a[:])#complete string
# print(a[1:10:2])
# negative slicing
# The message only contains a code block labeled python with the text "negative slicing" inside it, so I'm not sure what you'd like to know.
# Here's a quick rundown of negative slicing in Python in case that's what you're after.
# Slicing with negatives follows seq[start:stop:step], with stop excluded:
# a = "abcdef"
# print(a[-1]) # 'f'  (last item)
# print(a[-2])   # 'e'
# print(a[-3:])     # 'def'    last 3 items
# print(a[:-2])    # 'abcd'   everything except last 2
# print(a[-4:-1])   # 'cde'
# print(a[::-1])    # 'fedcba' reversed (negative step)
# print(a[-1:-4:-1])  # 'fed'  walk backwards from the end
# print(a[-5:-1])

# reverse string
# a = "abcdef"
# print(a[::-1])

# reverse of a number
# eg if we input 123 we should get 321 in return

# a = 123
# rev = 0
# while a > 0:
#     rem = a % 10
#     rev = rev * 10 + rem
#     a = a // 10
# print(rev)  # 321

# Negative numbers. while a > 0 skips negatives, so -123 prints 0. To handle them:

# a = -123
# n = abs(a)
# rev = 0
# while n > 0:
#     n, rem = divmod(n, 10)
#     rev = rev * 10 + rem
# print(-rev if a < 0 else rev)  # -321

# factorial of a input
# eg factorial of 5 = 1*2*3*4*5

# a = "hello"
# for i in a:#i = h i = e i = l
#     print(i)#h e

# immutable data type - string are immutable data type which means we connot change the value of a string once it is created

#updattion not possible
# a = "hello"
# a = [0] = "m"
# print(a)

#insertion not possible
# a = "hello"
# a = [5] = "m"
# print(a)

#delete string
# a = "hello"
# del a[1]
# print(a)

#delete complete string
# a = "hello"
# del a
# print(a)

#f - string An f-string (formatted string literal) is Python’s way of putting variables and expressions directly inside a string. 
# Add f before the quotes and write the code inside {}

# name = "ammu"
# age = 25
# print("my name is", name, "and age is", age)
# print("my name is" + name, "and age is" + age) not possiable because string and integer not working using f-string
# print(f"my name is {name} and age is {age}")
# print(f"addition is {10 + 5}")

#capitalize() - converts first char to uppercase

# a = "welcome to python"
# b = a.capitalize()
# print(b)

#count() - returns the number of times a specified value occure in a string
# a = "welcome to python"
# print(a.count("t"))
# print(a.count("python"))

#upper()

# a = "welcome to python"
# print(a.upper())

#lower()

# a = "WELCOME TO PYTHON"
# print(a.lower())

# isupper()

# a = "WELCOME TO PYTHON"
# print(a.isupper())


# islower()

# a = "WELCOME TO PYTHON"
# print(a.islower())

#title()

# a = "WELCOME TO PYTHON"
# print(a.title())

#istitle()

# a = "WELCOME TO PYTHON"
# print(a.istitle())

#isalpha() - isalpha checks whether a character or string contains only alphabetic letters

# a = "WELCOME TO PYTHON123456789"
# print(a.isalpha())

#isalnum() - a–z, A–Z) and numbers (0–9), with no spaces or symbols.

# a = "WELCOMETOPYTHON123456789"
# print(a.isalnum())

#isdigit()

# a = "12345679"
# print(a.isdigit())

#isdigit()

# a = "12345679"
# print(a.isnumeric())

#isdecimal()

# a = "12345679"
# print(a.isdecimal())

#find() - The find() method searches through a collection or string to locate the first matching item or substring, 
# though its exact behavior depends on the programming language or tool you are using. returns the index position otherwise -1

# a = "welcome tow pytwhon"
# print(a.find("w"))
# print(a.find("w", 12, 17))
# print(a.find("z"))


#index() - returns the index position otherwise error

# a = "welcome to python"
# print(a.index("python"))
# print(a.index("w"))
# print(a.index("z"))

#rindex(), rfind()

# a = "welcome to python"
# print(a.rindex("t"))
# print(a.rfind("o"))

# len()

# a = "hello world"
# print(len(a))

# strip()

# a ="   hello world  "
# print(len(a))
# print(a)
# b = a.strip()
# print(b)
# print(len(b))

# lstrip()

# a ="   hello world  "
# print(len(a))
# print(a)
# b = a.lstrip()
# print(b)
# print(len(b))

# rstrip()

# a ="   hello world  "
# print(len(a))
# print(a)
# b = a.rstrip()
# print(b)
# print(len(b))

#swapcase()

# a = "WELCOME to python"
# b = a.swapcase()
# print(b)

#zfill() - is a Python string method that pads a string with zeros on the left until it reaches a given length.
# The name means "zero fill". add zeros to the begining of the string

# a = "50"
# b = a.zfill(10)
# print(b)

#isspace()

# a = "   "
# print(a.isspace())

# replace() - replace() is a Python string method that returns a copy of the string with one substring swapped for another.

# a  = "welcome to python"
# print(a.replace("python", "java"))

# a  = "welcome to pythontttttttttt"
# print(a.replace("t", "c"))
# print(a.replace("t", "c", 2))

#startswith()

# a = "welcome to python"
# print(a.startswith("w"))
# print(a.startswith("t"))

#endswith()

# a = "welcome to python"
# print(a.endswith("W"))
# print(a.endswith("n"))

#split(), rsplit()

# a = "welcome#to#python#hello"
# print(a.split("#"))
# print(a.split("#", 2))
# print(a.rsplit("#", 2))

#ljust(), rjust()

# a = "welcome"
# print(a.ljust(10))
# print(a.ljust(10, "#"))
# print(a.rjust(10))
# print(a.rjust(10, "*"))

#escape character
# to insert a character that are illegal in a string use a escape character. an escape character is a back slash followed by the character you want to insert.

# a = "we are the so called\"vikings\"from the north"
# print(a)

# # \n - nextline
# a = "we are the so called \nfrom the north"
# print(a)

# # \b - backspace
# a = "we are the so called \bfrom the north"
# print(a)

# # \n - tabspace
# a = "we are the so called \tfrom the north"
# print(a)

# a = "welcome"
# for i in a:
#     print(i)

# range()
# a = "welcome"
# for i in range(len(a)):#range(7) 0, 1, 2....6
#     print(i)
#     print(a[i])#a[0] a[1]

#while
# i = 0
# a = "welcome"
# while i < (len(a)):
#     print(a[i])
#     i += 1

# a = "hello"
# b = "world"
# print(a +" "+ b)

# ---------------------------------------------------------------------------------->


# reverse()

# a = [10, 20, 30, 40, 50, 60, 70, 80, 30]
# a.reverse()
# print(a)

# sort() - ascending

# a = [87, 23, 56, 12, 70]
# a.sort()
# print(a)

# descending

# a = [87, 23, 56, 12, 70]
# a.sort(reverse=True)
# print(a)

# all capital letter being sorted first

# a = ["banana", "Apple", "orange", "kiwi", "mango"]
# a.sort()
# print(a)

# returns the index position of the specified item

# a = [87, 23, 56, 12, 70, 89, 56, 90]
# print(a.index(56, 3))

#count - no:of items

# a = [87, 23, 56, 12, 70, 89, 56, 90]
# print(a.count(56))

#copy()

# This code shows three ways to copy a list in Python, and why plain assignment (=) is not a real copy.
# 1. Assignment (list2 = list1)
# list2 = list1 does not create a new list. Both names point to the same list object in memory. That's why:
# Changing list1[0] also changes list2
# id(list1) and id(list2) are identical (same memory address)

# list1 = [87, 23, 56, 12, 70, 89, 56, 90]
# list2 = list1
# list1[0] = 800
# print(list1)
# print(list2)
# print(id(list1))
# print(id(list2))


# copy() method - list1.copy() creates a new list with the same values. 
# Now list1 and list2 are two separate boxes, so changing one does not affect the other.

# list1 = [87, 23, 56, 12, 70, 89, 56, 90]
# list2 = list1.copy()
# list1[0] = 800
# print(list1)
# print(list2)

#3.list() constructor -shallow copy Both copy() and list() make a shallow copy. 
# This is fine for simple values like numbers, but if the list contains other lists, the inner lists are still shared:
    
# list1 = [87, 23, 56, 12, 70, 89, 56, 90]
# list2 = list(list1)
# list1[4] = 800
# print(list1)
# print(list2)

# joins()

# list1 = [87, 23, 56, 12, 70, 89, 56, 90]
# list2 = [70, 89, 56, 90]
# print(list1 + list2)

# nested list.

# a = [[2, 3], [8, 9], [4, 5]]
# print(a[1][1])

# list comprehension

# it offers to shoter syntax when you want to create a new list based on the values on the existing list.

# A list comprehension is a shorter way to build a new list from an existing one. 
# Your notes already show the idea well, so here's how the pieces fit together.

# The long way (the for loop)

# a = ["apple", "orange", "cherry", "mango", "kiwi"]
# new_list = []
# for i in a:
#     if "a" in i:
#         new_list.append(i)
# print(new_list)

# The short way (list comprehension)
# Part	                        Meaning
# ---------------------->       ----------------------------------------------------------------------------->
# expression	                What to put in the new list (the item itself, or something done to it)

# for item in iterable	        The loop over the existing list

# if condition	                Optional filter: only items that pass are included
# ---------------------->      ------------------------------------------------------------------------------>

# Syntax
# new_list = [expression for item in itrable if condition == True]

# a = ["apple", "orange", "cherry", "mango", "kiwi"]
# new_list = [i.upper() for i in a if "a" in i]
# print(new_list)

# Two small notes:
# The == True in your syntax line isn't needed. if condition already checks for truthiness, so if "a" in i is enough.
# The if part is optional. Without it, the comprehension transforms every item:

# a = [i for i in range(1, 11) if i <5]
# print(a)

# sequence type
# ----------------------------->

# tuple
# tuple - ordered datatype, multiple datatypes allowed - hetrogenous
# duplicates allowed

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# print(a)
# print(type(a))

#access using index position

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# print(a)
# print(a[0])
# print(a[3])

# negative indexing - right to left

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# print(a[-1])

# slicing

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# print(a[1:6])
# print(a[-7:-2])

# reverse

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# print(a[::-1])

# immutable are tuple
# ---------------------------------------------------------------------->

# updation not possible

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# a[0] = 100
# print(a)

# insertion not possible

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# a[9] = 100
# print(a)

# delection not possible

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# del a[1]
# print(a)

# entire tuple can be deleted

# a = (10, 20, 30, 40, "apple", 12.5, 1 + 6j, 10, 20)
# del a
# print(a)

# To create tuple with only one item. you have to add a comma "," after the item otherwise it will not recoganize it as tuple.

# a = ("apple",)
# print(type(a))

# This code shows how to convert between a tuple and a list in Python. 
# The key idea: tuples are immutable (can't be changed), lists are mutable (can be changed). 
# To "modify" a tuple, you convert it to a list, change it, and convert it back.
# tuple → list() → modify → tuple() → new tuple This is the standard workaround when you need to "change" a tuple, such as adding, removing, or updating elements.

# a = (10, 20, 30, 40)
# print(a)
# print(type(a))
# b = list(a)
# print(b)
# print(type(b))
# b.append(100)
# print(b)
# a = tuple(b)
# print(a)

# join tuple

# a = (10, 20, 30, 40)
# b = (100, 200, 300, 400)
# print(a + b)

#multiple tuple - repetation

# a = (10, 20, 30, 40)
# print(a * 3)

#count - returns the no:of times a specified value occure

# a = (10, 20, 30, 40, 60, 40)
# print(a.count(40))

#index - returns the index position

# a = (10, 20, 30, 40, 60, 40)
# print(a.index(40))

# This code creates a tuple with six values and then finds the smallest and largest of them.

# a = (10, 20, 30, 40, 60, 40)
# print(min(a))
# print(max(a))

# loop
# ---------------------------------------------------->

# a = (10, 20, 30, 40, 60, 40)
# for i in a:
#     print(a)

# a = (10, 20, 30, 40, 60, 40)
# for i in range(len(a)): #range(6) - i = 0, i = 5
#     print(a[i])


# while loop

# a = (10, 20, 30, 40, 60, 40)
# i = 0
# while i < len(a):
#     print(a[i])
#     i += 1

# packing and unpacking
# ------------------------------------------------------>

# packing
# when we create a tuple, we normally assign values to it this called packing.
# a = (10, 20, 30) - this is packing

# unpacking
# we are allowed to extract the values back into variable this called unpacking.
# the no:of variable must match the no:of values in the tuple. if not you must use an asterisk to collect the remaining values as a list.

# fruits = ("apple", "banana", "cherry")
# (green, yellow, red) = fruits
# print(green)
# print(red)

# a = (10, 20, 30)
# (b, c, d) = a
# print(d)

# ValueError: not enough values to unpack (expected 4, got 3)

# fruits = ("apple", "banana", "cherry")
# (green, yellow, red, blue) = fruits
# print(green)
# print(red)

# ValueError: too many values to unpack (expected 2, got 3)

# fruits = ("apple", "banana", "cherry")
# (green, yellow) = fruits
# print(green)

# asterisk

# fruits = ("apple", "banana", "cherry", "mango")
# (green, *yellow) = fruits
# print(green)
# print(yellow)

# fruits = ("apple", "banana", "cherry", "mango")
# (*green, yellow) = fruits
# print(green)
# print(yellow)

# fruits = ("apple", "banana", "cherry", "mango")
# (*green, yellow, red) = fruits
# print(green)
# print(yellow)
# print(red)

# Python allows only one starred variable (*) in a single unpacking assignment. This line causes an error:

# fruits = ("apple", "banana", "cherry", "mango")
# (*green, yellow, *red) = fruits
# print(green)
# print(yellow)
# print(red)

# Fibonacci - is a sequance of the number is which where each number is the sum of the previous two numbers. the series starts with 0 and 1

# n = int(input("Enter the Number: ")) #5
# a = 0
# b = 1
# for i in range(n): #range(5)0 1 2 3 4
#     print(a, end=" ") #0 1 1
#     c = a + b #0 + 1 = 1, 1 + 1 = 2, 1 + 2 = 3
#     a = b #1
#     b = c #1