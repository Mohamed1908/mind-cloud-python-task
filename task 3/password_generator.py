import random
import string

def generate_password(length):
    """Generate a secure password with the specified length."""
    
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    special_chars = '!@#$%^&*()_-+=<>?/[]{}|'
    
    # Ensure we have at least one character from each category
    password = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits),
        random.choice(special_chars)
    ]
    
    # Fill the rest of the password length with random choices from all categories
    all_chars = lowercase + uppercase + digits + special_chars
    password.extend(random.choice(all_chars) for _ in range(length - 4))
    
    # Shuffle the password to randomize the positions of the required characters
    random.shuffle(password)
    
    # Convert the list to a string
    return ''.join(password)

def main():
    
    while True:
        try:
            length = int(input("Enter the desired password length (minimum 4): "))
            if length < 4:
                print("Password length must be at least 4 characters.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")
    
    password = generate_password(length)
    print("\nGenerated Password:", password)

if __name__ == "__main__":
    main()