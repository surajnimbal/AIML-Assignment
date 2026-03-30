# 12/02/2026

# Smart Input Program : Build a Python program that takes name, age, hobby and prints a personalized message while categorizing age using conditionals.

name = input("Enter your name: ")
age = int(input("Enter your age: "))
hobby = input("Enter your hobby: ")

if age < 13:
    category = "Child"
elif age < 20:
    category = "Teenager"
elif age < 60:
    category = "Adult"
else:
    category = "Senior"

print("\n--- Personalized Message ---")
print(f"Hello {name}!")
print(f"You are a {category}.")
print(f"It's great that you enjoy {hobby}!")