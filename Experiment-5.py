1 #String Concatenation
first = input("Enter First Name : ")
last = input("Enter Last Name : ")
fullname = first + " " + last
print("Full Name :", fullname)

2 #String Slicing
text = input("Enter String : ")
print("First 5 Characters :", text[:5])
print("Last 5 Characters :", text[-5:])
print("Reverse :", text[::-1])

3 #String Methods
text = input("Enter Text : ")
print("Upper :", text.upper())
print("Lower :", text.lower())
print("Title :", text.title())
print("Length :", len(text))

4 #Count Words
sentence = input("Enter Sentence : ")
words = sentence.split()
print("Number of Words :", len(words))

5 #Palindrome String
text = input("Enter String : ")
if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")

6 #Character Frequency
text = input("Enter String : ")
for ch in sorted(set(text)):
    print(ch, "=", text.count(ch))

7 #Anagram Check
s1 = input("Enter First String : ")
s2 = input("Enter Second String : ")
if sorted(s1.lower()) == sorted(s2.lower()):
    print("Anagram")
else:
    print("Not Anagram")

8 # Email Validation using Regex
import re
email = input("Enter Email : ")
pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
if re.fullmatch(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")

9 #Password Strength Checker
import re
password = input("Enter Password : ")
pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$'
if re.fullmatch(pattern, password):
    print("Strong Password")
else:
    print("Weak Password")

10 #Mobile Number Validation
import re
mobile = input("Enter Mobile Number : ")
if re.fullmatch(r'[6-9]\d{9}', mobile):
    print("Valid Mobile Number")
else:
    print("Invalid Mobile Number")

11 #PAN Card Validation
import re
pan = input("Enter PAN Number : ")
if re.fullmatch(r'[A-Z]{5}[0-9]{4}[A-Z]', pan):
    print("Valid PAN")
else:
    print("Invalid PAN")

12 #Aadhaar Number Validation
import re
aadhaar = input("Enter Aadhaar Number : ")
if re.fullmatch(r'\d{12}', aadhaar):
    print("Valid Aadhaar")
else:
    print("Invalid Aadhaar")

13 #URL Validation
import re
url = input("Enter URL : ")
pattern = r'https?://(www\.)?[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
if re.fullmatch(pattern, url):
    print("Valid URL")
else:
    print("Invalid URL")

14 #Username Validation
import re
username = input("Enter Username : ")
if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]{5,15}', username):
    print("Valid Username")
else:
    print("Invalid Username")

15 # Login Validation System
import re

email = input("Email : ")
password = input("Password : ")
email_pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
password_pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$'
if re.fullmatch(email_pattern, email):
    if re.fullmatch(password_pattern, password):
        print("Login Successful")
    else:
        print("Weak Password")
else:
    print("Invalid Email")
