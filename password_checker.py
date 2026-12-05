password = input("Enter password: ")

if len(password) < 8:
    print("Weak: too short")
elif password.isdigit():
    print("Weak: only numbers")
else:
    print("Strong password!")
