import re
password = input("Enter your password: ")
length = len(password) >= 8
upper = re.search("[A-Z]", password)
number = re.search("[0-9]", password)
special = re.search("[@#$%^&*]", password)
if length and upper and number and special:
    print("Strong Password")
else:
    print("Weak Password")
    print("Make sure your password has:")
    print("- At least 8 characters")
    print("- One uppercase letter")
    print("- One number")
    print("- One special character")