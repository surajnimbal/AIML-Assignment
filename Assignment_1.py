# 07/02/2026 

#Create a strong code for password authentication using python.

password = input("Create a password: ")

if len(password) < 8:
    print("Weak password: Must be at least 8 characters")
elif not any(char.isdigit() for char in password):
    print("Weak password: Must include a number")
elif not any(char.isupper() for char in password):
    print("Weak password: Must include an uppercase letter")
elif not any(char.islower() for char in password):
    print("Weak password: Must include a lowercase letter")
elif not any(char in "!@#$%^&*" for char in password):
    print("Weak password: Must include a special character")
else:
    print("Strong password created successfully!")
 
    attempt = input("Enter your password to login: ")
    
    if attempt == password:
        print("Login successful ✅")
    else:
        print("Incorrect password ❌")