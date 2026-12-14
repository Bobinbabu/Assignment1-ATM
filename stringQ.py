# 1.Count all lower case, upper case, digits, and special symbols from a given string
# ------------------------------------------------------------------------------------------------->

# upper = 0
# lower = 0
# digit = 0
# specialsymbols = 0
# a = "Hello World 2026!@#"

# for i in a:
#     if i.isupper():
#         upper += 1
#     elif i.islower():
#         lower += 1
#     elif i.isdigit():
#         digit += 1
#     else:
#         specialsymbols += 1
        
# print("Uppercase:", upper)
# print("Lowercase:", lower)
# print("Digits:", digit)
# print("Special symbols:", specialsymbols)

# 2.Given two strings, s1 and s2, create a mixed String
# Note: create a third-string made of the first char of s1 then the last char of s2, Next, the second char of s1 and second last char of s2, and so on. Any leftover chars go at the end of the result.
# Given:
# s1 = "Abc"
# s2 = "Xyz"
# Expected Output:AzbycX
# ------------------------------------------------------------------------------------------------------->

# s1 = "Abc"
# s2 = "Xyz"

# result = ""
# length = min(len(s1), len(s2))

# for i in range(length):
#     result += s1[i] + s2[-1 - i]

# result += s1[length:]
# result += s2[:len(s2) - length]

# print(result)



# 3.Split a given string on hyphens into several substrings and display each substringGiven:
# str1 = Emma-is-a-data-scientist
# -------------------------------------------------------------------------------------------------------------->

# str1 = "Emma-is-a-data-scientist"

# sub_strings = str1.split("-")
# for i in sub_strings:
#     print(i)

# 4. Write a Python program to get a string made of the first 2 and the last 2 chars from a given a string.
# If the string length is less than 2, return instead of the empty string. 
# Sample String : 'w3resource'
# Expected Result : 'w3ce'
# Sample String : 'w3'
# Expected Result : 'w3w3'
# Sample String : ' w'
# Expected Result : Empty String
# -------------------------------------------------------------------------------------------------------------->

# a = input("Enter the String: ")
# if len(a) >= 2:
#     result = a[0] + a[1] + a[len(a)-2] + a[len(a)-1]
# else:
#     result = "Empty String"
# print(result)

# 5. Write a Python program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself. 
# Sample String : 'restart'
# Expected Result : 'resta$t'
# -------------------------------------------------------------------------------------------------------------->

# s = "restart"
# first_char = s[0]
# result = first_char
# for i in range(1, len(s)):
#     if s[i] == first_char:
#         result = result + "$"
#     else:
#         result = result + s[i]
# print(result)

# 6. Write a Python program to add 'ing' at the end of a given string(length should be at least 3).
# If the given string already ends with 'ing' then add 'ly' instead. If the string length of the given string is less than 3, leave it unchanged. 
# Sample String : 'abc'
# Expected Result : 'abcing'
# Sample String : 'string'
# Expected Result : 'stringly'
# -------------------------------------------------------------------------------------------------------------->

# a = input("Enter the String: ")
# if len(a) < 3:
#     print(a)
# else:
#     if a[-3:] == "ing":
#         a = a + "ly"
#     elif a[-3:] != "ing":
#         a = a + "ing"
#     print(a)