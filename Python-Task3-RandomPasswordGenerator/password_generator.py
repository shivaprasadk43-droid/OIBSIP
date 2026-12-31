import random
import string

print("===== RANDOM PASSWORD GENERATOR =====")

while True:
    try:
        length = int(input("Enter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.")
            continue

        break
    except ValueError:
        print("Please enter a valid number.")

characters = ""

print("\nChoose at least TWO character types:")

if input("Include uppercase letters? (y/n): ").lower() == "y":
    characters += string.ascii_uppercase

if input("Include lowercase letters? (y/n): ").lower() == "y":
    characters += string.ascii_lowercase

if input("Include numbers? (y/n): ").lower() == "y":
    characters += string.digits

if input("Include symbols? (y/n): ").lower() == "y":
    characters += string.punctuation

if sum([
    any(c in string.ascii_uppercase for c in characters),
    any(c in string.ascii_lowercase for c in characters),
    any(c in string.digits for c in characters),
    any(c in string.punctuation for c in characters)
]) < 2:
    print("Please select at least TWO character types.")
else:
    while True:
        password = ''.join(
            random.choice(characters) for _ in range(length)
        )

        print("\nYour generated password:", password)

        again = input("Generate another password? (y/n): ")

        if again.lower() != "y":
            print("Thank you for using Password Generator!")
            break