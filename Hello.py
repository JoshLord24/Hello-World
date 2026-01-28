# This program prints 'Hello, (Name)!'
name = input("What is your name? ").title()
clean = " ".join(name.split())
print(f"Cleaned name: {clean}")
if name == "Josh":
    print("Welcome back, Josh!")
else:
    print(f"Hello, {clean}!")