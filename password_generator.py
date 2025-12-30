import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

print("=== Password Generator ===")

try:
    length = int(input("Enter password length: "))
    if length < 6:
        print("Password should be at least 6 characters long.")
    else:
        print("Generated Password:", generate_password(length))
except ValueError:
    print("Please enter a valid number.")
