import random
import string


def generate_password(length):
    if length < 4:
        return "Password length should be at least 4 characters."


    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))    
    return password




print(" Password Generator")

length = int(input("Enter password length: "))
password = generate_password(length)

print("Generated Password:", password)

