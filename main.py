import random
import string

def generate_password(length=12):
    """
    Generate a random password with lowercase, uppercase letters and numbers.
    
    Args:
        length (int): Length of the password (default: 12)
    
    Returns:
        str: Generated password
    """
    if length < 4:
        raise ValueError("Password length should be at least 4 characters")
    
    # Define character sets
    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    
    # Ensure at least one character from each category
    password_chars = [
        random.choice(lowercase),
        random.choice(uppercase),
        random.choice(digits)
    ]
    
    # Fill the remaining length with random characters from all categories
    all_chars = lowercase + uppercase + digits
    remaining_length = length - 3
    
    for _ in range(remaining_length):
        password_chars.append(random.choice(all_chars))
    
    # Shuffle the password characters to randomize positions
    random.shuffle(password_chars)
    
    # Convert list to string
    password = ''.join(password_chars)
    
    return password

def generate_multiple_passwords(count=5, length=12):
    """
    Generate multiple random passwords.
    
    Args:
        count (int): Number of passwords to generate
        length (int): Length of each password
    
    Returns:
        list: List of generated passwords
    """
    passwords = []
    for i in range(count):
        password = generate_password(length)
        passwords.append(password)
    
    return passwords

def main():
    """Main function to demonstrate password generation."""
    print("Random Password Generator")
    print("=" * 25)
    
    try:
        # Get user input
        length = int(input("Enter password length (minimum 4): "))
        count = int(input("How many passwords to generate? "))
        
        if length < 4:
            print("Password length must be at least 4 characters. Using default length 12.")
            length = 12
        
        # Generate passwords
        passwords = generate_multiple_passwords(count, length)
        
        print(f"\nGenerated {count} password(s) of length {length}:")
        print("-" * 40)
        
        for i, password in enumerate(passwords, 1):
            print(f"Password {i}: {password}")
            
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Alternative simpler version
def simple_password_generator(length=12):
    """Simpler version without guaranteed character types."""
    characters = string.ascii_letters + string.digits
    password = ''.join(random.choice(characters) for _ in range(length))
    
    # Shuffle for extra randomness (though choice is already random)
    password_list = list(password)
    random.shuffle(password_list)
    return ''.join(password_list)

if __name__ == "__main__":
    # Run the main program
    main()
    
    # Demonstrate the simple version
    print("\n" + "=" * 40)
    print("Simple Password Generator Demo:")
    print("-" * 40)
    
    for i in range(3):
        password = simple_password_generator(10)
        print(f"Simple Password {i+1}: {password}")