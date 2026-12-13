import random
import string

store1 = string.digits + string.ascii_letters + "@#!&"
length = int(input("Enter your Password Length : "))

string1 = ""

for i in range(length):
    string1 = string1 + random.choice(store1)

print(string1)
